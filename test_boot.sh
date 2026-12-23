#!/usr/bin/env bash
# Boots a dedicated server with a pack's mods (through the Advanced Datacenter dev environment in ../datacenter),
# waits for "Done", runs a couple of commands, and prints errors and the KubeJS log.
# Usage: JAVA_HOME=<jdk21> ./test_boot.sh <pack id> [--playtest]
#   --playtest  also runs playtest.js: one simulated hour of play (DataCoin, contract pay, rack heat)
set -uo pipefail
cd "$(dirname "$0")"
PACK=$1
PLAYTEST=${2:-}
DIR=$(pwd)/test/$PACK
rm -rf "$DIR/config/heracles" "$DIR/config/ftbquests"   # quests come only from the pack
python build.py "$PACK" --download "$DIR" >/dev/null || exit 1
rm -f "$DIR"/mods/advanced-datacenter-*.jar   # the dev environment loads the mod from source
rm -rf "$DIR/world" "$DIR/logs"
# log what FTB Quests loaded (tasks, rewards, dependencies, an English title), compared below with quests.py
mkdir -p "$DIR/kubejs/server_scripts"
{ printf 'const QUEST_ITEMS = %s\n' "$(python quests.py --items "$PACK" | tr -d '\r')"; cat <<'JS'
ServerEvents.loaded(event => {
  const ITEMS = Java.loadClass('net.minecraft.core.registries.BuiltInRegistries').ITEM
  const RL = Java.loadClass('net.minecraft.resources.ResourceLocation')
  QUEST_ITEMS.forEach(id => { if (!ITEMS.containsKey(RL.parse(id))) console.warn(`QUESTITEM missing ${id}`) })
  event.server.scheduleInTicks(40, () => {
    const SQF = Java.loadClass('dev.ftb.mods.ftbquests.quest.ServerQuestFile')
    let file = SQF.INSTANCE
    console.info(`QUESTFILE chapters=${file.getAllChapters().size()} groups=${file.getChapterGroups().size()}`)
    let links = 0
    file.getAllChapters().forEach(c => { links += c.getQuestLinks().size() })
    console.info(`QUESTLINKS ${links}`)
    file.forAllQuests(q => {
      console.info(`QUESTCHECK ${q.getCodeString()} tasks=${q.getTasks().size()} rewards=${q.getRewards().size()} deps=${q.streamDependencies().count()}`)
      console.info(`QUESTTITLE ${q.getCodeString()} ${q.getTitle().getString()}`)
    })
  })
})
JS
} > "$DIR/kubejs/server_scripts/zz_questcheck.js"
rm -f "$DIR/kubejs/server_scripts/zz_playtest.js"
[ "$PLAYTEST" = "--playtest" ] && cp playtest.js "$DIR/kubejs/server_scripts/zz_playtest.js"
echo "eula=true" > "$DIR/eula.txt"
printf 'online-mode=false\nserver-port=25599\nlevel-name=world\nspawn-monsters=false\n' > "$DIR/server.properties"
LOG=$DIR/boot.log
(cd ../datacenter && ./gradlew runServer -PserverDir="$DIR" > "$LOG" 2>&1) &
end=$((SECONDS + 900))
until grep -qE "Done \([0-9.,]+s\)!" "$LOG" 2>/dev/null; do
  if (( SECONDS > end )); then echo "BOOT TIMEOUT"; break; fi
  if grep -qE "BUILD FAILED|Crash report saved|Failed to start the minecraft server|Missing or unsupported mandatory dependencies" "$LOG"; then echo "BOOT FAILED"; break; fi
  sleep 5
done
grep -oE "Done \([0-9.,]+s\)!" "$LOG" && echo "BOOT OK"
# the quest check runs on ServerEvents.loaded and its log can land a moment after "Done": wait for it before stopping
end=$((SECONDS + 60))
until grep -q "QUESTCHECK" "$DIR/logs/kubejs/server.log" 2>/dev/null || (( SECONDS > end )); do sleep 2; done
sleep 2
if [ "$PLAYTEST" = "--playtest" ]; then
  end=$((SECONDS + 900))
  until grep -q "PLAYTEST_DONE" "$DIR/logs/kubejs/server.log" 2>/dev/null; do
    if (( SECONDS > end )); then echo "PLAYTEST TIMEOUT"; break; fi
    sleep 5
  done
fi
powershell -NoProfile -Command "Get-CimInstance Win32_Process | Where-Object { (\$_.Name -match 'java') -and \$_.CommandLine -match 'datacenter' -and \$_.CommandLine -notmatch 'GradleDaemon' -and \$_.CommandLine -notmatch 'datacenter-host' } | ForEach-Object { Stop-Process -Id \$_.ProcessId -Force }" || true
sleep 3
echo "--- errors"; grep -E "/ERROR\]|Exception|Missing or unsupported" "$LOG" | grep -v "No key layers" | cut -c1-260 | head -25
echo "--- quests"
grep -hoE "QUESTCHECK .*" "$DIR"/logs/kubejs/server.log 2>/dev/null | sed 's/^QUESTCHECK //' | sort > "$DIR/quests.loaded"
python quests.py --expected "$PACK" | tr -d '\r' > "$DIR/quests.expected"
if diff "$DIR/quests.expected" "$DIR/quests.loaded" > "$DIR/quests.diff"; then
  echo "QUESTS OK: $(wc -l < "$DIR/quests.loaded") loaded as generated"
else
  echo "QUESTS DIFFER (expected < > loaded):"; head -20 "$DIR/quests.diff"
fi
grep -hoE "QUESTITEM .*" "$DIR"/logs/kubejs/server.log 2>/dev/null || echo "QUEST ITEMS OK: every item id exists"
grep -hoE "QUESTFILE .*|QUESTLINKS .*" "$DIR"/logs/kubejs/server.log 2>/dev/null
grep -hoE "QUESTTITLE .*" "$DIR"/logs/kubejs/server.log 2>/dev/null | head -3
echo "--- ftbquests"; grep -iE "ftbquests|FTB Quests" "$LOG" | grep -iE "error|warn|fail|invalid|unknown" | cut -c1-260 | head -15
echo "--- kubejs"; grep -hE "ERROR|WARN|\[Uptime" "$DIR"/logs/kubejs/server.log 2>/dev/null | cut -c1-260 | head -20
if [ "$PLAYTEST" = "--playtest" ]; then
  echo "--- playtest"; grep -hoE "PLAYTEST .*" "$DIR"/logs/kubejs/server.log; grep -hE "Sprint completed" "$LOG" | sed 's/^.*\]: //'
fi
