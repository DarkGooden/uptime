#!/usr/bin/env bash
# Screenshots of a pack's quest book, to check its look without playing: runs the pack's client (through the Advanced
# Datacenter dev environment in ../datacenter) in a copy of the boot test's world, completes a few quests so every state
# shows, opens each chapter and a few quests, saves the screenshots in test/<pack>-client/screenshots and quits.
# Usage: JAVA_HOME=<jdk21> ./preview_quests.sh <pack id> [quest ...]   (quests to open; default: welcome rack)
set -uo pipefail
cd "$(dirname "$0")"
PACK=$1; shift
QUESTS=${*:-welcome rack}
DIR=$(pwd)/test/$PACK-client
[ -d "test/$PACK/world" ] || ./test_boot.sh "$PACK" >/dev/null   # a world made by the pack's server
python build.py "$PACK" --download "$DIR" --client >/dev/null || exit 1
rm -f "$DIR"/mods/advanced-datacenter-*.jar "$DIR"/*.mrpack   # the dev environment loads the mod from source
rm -rf "$DIR/saves/Preview" "$DIR/screenshots" "$DIR/config/heracles" "$DIR/logs"
mkdir -p "$DIR/saves" "$DIR/kubejs/client_scripts"
cp -r "test/$PACK/world" "$DIR/saves/Preview"
cp -r "packs/$PACK/overrides/config/heracles" "$DIR/config/heracles"
rm -f "$DIR/saves/Preview/session.lock"
printf 'version:3955\npauseOnLostFocus:false\nonboardAccessibility:false\ntutorialStep:none\nguiScale:2\nnarrator:0\nsoundCategory_master:0.0\nmaxFps:60\nrenderDistance:6\n' > "$DIR/options.txt"

CHAPTERS=$(python -c "import json,sys; print(json.dumps(open(sys.argv[1], encoding='utf-8').read().split('\n')))" "packs/$PACK/overrides/config/heracles/groups.txt")
# first quests of each chapter done, so locked, open, claimable and done all show
DONE=$(python -c "
import json, sys, quests
done = []
for g, _i, qs in quests.PACKS[sys.argv[1]]:
    done += [q['id'] for q in qs[:max(1, len(qs) // 3)]]
print(json.dumps(done))" "$PACK")
OPEN=$(python -c "
import json, sys, quests
where = {q['id']: g for g, _i, qs in quests.PACKS[sys.argv[1]] for q in qs}
print(json.dumps([[where[q], q] for q in sys.argv[2:]]))" "$PACK" $QUESTS)
cat > "$DIR/kubejs/client_scripts/zz_preview.js" <<JS
const GROUPS = $CHAPTERS
const DONE = $DONE
const OPEN = $OPEN
const MC = Java.loadClass('net.minecraft.client.Minecraft')
const Screenshot = Java.loadClass('net.minecraft.client.Screenshot')
const NH = Java.loadClass('earth.terrarium.heracles.common.network.NetworkHandler')
const OpenGroup = Java.loadClass('earth.terrarium.heracles.common.network.packets.groups.OpenGroupPacket')
const OpenQuest = Java.loadClass('earth.terrarium.heracles.common.network.packets.quests.OpenQuestPacket')
let t = 0
// a world from the dedicated server asks for a backup first: load it without one
NativeEvents.onEvent('net.neoforged.neoforge.client.event.ScreenEvent\$Init\$Post', e => {
  if (String(e.getScreen()).indexOf('BackupConfirmScreen') < 0) return
  const buttons = []
  e.getListenersList().forEach(w => { if (String(w).indexOf('Button') >= 0) buttons.push(w) })
  buttons.forEach(b => console.info('PREVIEW button ' + b.getMessage().getString()))
  if (buttons.length > 1) buttons[1].onPress()
})
const shots = []
GROUPS.forEach((g, i) => shots.push(['group', g, null, 'chapter_' + (i + 1)]))
OPEN.forEach(([g, q]) => shots.push(['quest', g, q, 'quest_' + q]))
ClientEvents.tick(event => {
  let mc = MC.getInstance()
  if (!mc.player) return
  t++
  if (t == 100) {
    let srv = mc.getSingleplayerServer()
    DONE.forEach(d => srv.getCommands().performPrefixedCommand(srv.createCommandSourceStack(), 'heracles complete ' + d + ' @a'))
  }
  let k = Math.floor((t - 200) / 60), phase = (t - 200) % 60
  if (t < 200 || k > shots.length) return
  if (k == shots.length) { if (phase == 0) { console.info('PREVIEW_DONE'); mc.stop() } return }
  let kind = shots[k][0], g = shots[k][1], q = shots[k][2], name = shots[k][3]
  if (phase == 0) NH.CHANNEL.sendToServer(kind == 'group' ? new OpenGroup(g) : new OpenQuest(g, q))
  if (phase == 50) Screenshot.grab(mc.gameDirectory, name + '.png', mc.getMainRenderTarget(), m => {})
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
