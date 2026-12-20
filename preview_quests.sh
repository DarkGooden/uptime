#!/usr/bin/env bash
# Screenshots of a pack's quest book, to check its look without playing: runs the pack's client (through the Advanced
# Datacenter dev environment in ../datacenter) in a copy of the boot test's world, completes a few quests so every state
# shows, opens each chapter and a few quests, saves the screenshots in test/<pack>-client/screenshots and quits.
# Usage: JAVA_HOME=<jdk21> ./preview_quests.sh <pack id> [quest ...]   (quests to open; default: welcome rack)
#   LANG_CODE=pt_pt for the Portuguese book (default en_us)
#   STAGES_DONE=N: instead of a third of each chapter, finish the Roadmap's first N stages (and everything they need),
#   as a player would, so the chapters that are still closed stay hidden
set -uo pipefail
cd "$(dirname "$0")"
PACK=$1; shift
QUESTS=${*:-welcome rack}
DIR=$(pwd)/test/$PACK-client
[ -d "test/$PACK/world" ] || ./test_boot.sh "$PACK" >/dev/null   # a world made by the pack's server
python build.py "$PACK" --download "$DIR" --client >/dev/null || exit 1
rm -f "$DIR"/mods/advanced-datacenter-*.jar "$DIR"/*.zip   # the dev environment loads the mod from source
rm -rf "$DIR/saves/Preview" "$DIR/screenshots" "$DIR/config/heracles" "$DIR/config/ftbquests" "$DIR/logs" \
  "$DIR/kubejs/assets/heracles" "$DIR/kubejs/client_scripts/heracles_client_fix.js"   # left from the Heracles book
mkdir -p "$DIR/saves" "$DIR/kubejs/client_scripts" "$DIR/config"
cp -r "test/$PACK/world" "$DIR/saves/Preview"
rm -rf "$DIR/saves/Preview/ftbquests"   # progress from the server's run
cp -r "packs/$PACK/overrides/config/ftbquests" "$DIR/config/ftbquests"
rm -f "$DIR/saves/Preview/session.lock"
printf 'version:3955\npauseOnLostFocus:false\nonboardAccessibility:false\ntutorialStep:none\nguiScale:2\nnarrator:0\nsoundCategory_master:0.0\nmaxFps:60\nrenderDistance:6\nlang:'"${LANG_CODE:-en_us}"'\n' > "$DIR/options.txt"

# chapters to show, and the first third of each chapter done, so locked, open, claimable and done all show (hex ids)
read -r CHAPTERS DONE OPEN < <(python -c "
import json, sys, quests
P = quests.PACKS[sys.argv[1]]
chapters = [quests.hexid('chapter:' + c['key']) for g in P for c in g['chapters']]
n = int(sys.argv[2])
if n < 0:
    done = [quests.hexid('quest:' + q['id']) for g in P for c in g['chapters'] for q in c['quests'][:max(1, len(c['quests']) // 3)]]
else:
    deps = {q['id']: q['deps'] for g in P for c in g['chapters'] for q in c['quests']}
    want, todo = set(), ['stage_' + st['key'] for st in quests.STAGES[sys.argv[1]][:n]]
    while todo:
        i = todo.pop()
        if i not in want:
            want.add(i); todo += deps[i]
    done = [quests.hexid('quest:' + i) for i in want]
opened = [quests.hexid('quest:' + q) for q in sys.argv[3:]]
print(json.dumps(chapters, separators=(',', ':')), json.dumps(done, separators=(',', ':')), json.dumps(opened, separators=(',', ':')))" "$PACK" "${STAGES_DONE:--1}" $QUESTS | tr -d '\r')
cat > "$DIR/kubejs/client_scripts/zz_preview.js" <<JS
const CHAPTERS = $CHAPTERS
const DONE = $DONE
const OPEN = $OPEN
const MC = Java.loadClass('net.minecraft.client.Minecraft')
const Screenshot = Java.loadClass('net.minecraft.client.Screenshot')
const CQF = Java.loadClass('dev.ftb.mods.ftbquests.client.ClientQuestFile')
const JLong = Java.loadClass('java.lang.Long')
let t = 0
// a world from the dedicated server asks for a backup first: load it without one
NativeEvents.onEvent('net.neoforged.neoforge.client.event.ScreenEvent\$Init\$Post', e => {
  if (String(e.getScreen()).indexOf('BackupConfirmScreen') < 0) return
  const buttons = []
  e.getListenersList().forEach(w => { if (String(w).indexOf('Button') >= 0) buttons.push(w) })
  if (buttons.length > 1) buttons[1].onPress()
})
const shots = []
CHAPTERS.forEach((c, i) => shots.push([c, 'chapter_' + (i + 1)]))
OPEN.forEach(q => shots.push([q, 'quest_' + q]))
ClientEvents.tick(event => {
  let mc = MC.getInstance()
  if (!mc.player) return
  t++
  if (t == 100) {
    let srv = mc.getSingleplayerServer()
    DONE.forEach(d => srv.getCommands().performPrefixedCommand(srv.createCommandSourceStack(), 'ftbquests change_progress @a complete ' + d))
  }
  let k = Math.floor((t - 200) / 60), phase = (t - 200) % 60
  if (t < 200 || k > shots.length) return
  if (k == shots.length) { if (phase == 0) { console.info('PREVIEW_DONE'); mc.stop() } return }
  if (phase == 0) CQF.openBookToQuestObject(JLong.parseLong(shots[k][0], 16))
  if (phase == 50) Screenshot.grab(mc.gameDirectory, shots[k][1] + '.png', mc.getMainRenderTarget(), m => {})
})
JS

LOG=$DIR/client.log
(cd ../datacenter && ./gradlew runClient -PclientDir="$DIR" -PquickPlay=Preview --console=plain > "$LOG" 2>&1) &
end=$((SECONDS + 900))
until grep -q "PREVIEW_DONE" "$DIR/logs/kubejs/client.log" 2>/dev/null; do
  if (( SECONDS > end )); then echo "PREVIEW TIMEOUT"; break; fi
  if grep -qE "BUILD FAILED|Crash report saved|Missing or unsupported mandatory dependencies" "$LOG"; then echo "PREVIEW FAILED"; break; fi
  sleep 5
done
sleep 5
grep -E "zz_preview|Error in|error" "$DIR/logs/kubejs/client.log" 2>/dev/null | head -10
ls "$DIR/screenshots" 2>/dev/null
