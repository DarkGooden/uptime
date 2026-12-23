#!/usr/bin/env bash
# Screenshots of a running playtest world: a client of the pack joins the play server (play_server.sh) as the
# spectator "Camera", flies to each spot, saves a screenshot without the HUD and quits. The game is in English.
# Usage: JAVA_HOME=<jdk21> ./snap_play.sh <pack id> <out dir> "name x y z yaw pitch" ["name x y z yaw pitch" ...]
set -uo pipefail
cd "$(dirname "$0")"
PACK=$1; OUT=$2; shift 2
DIR=$(pwd)/test/$PACK-client
[ -d "$DIR/mods" ] || { echo "no client in $DIR: run preview_quests.sh $PACK once"; exit 1; }
SHOTS=$(python -c "
import json, sys
print(json.dumps([[a[0]] + [float(v) for v in a[1:6]] for a in (s.split() for s in sys.argv[1:])]))" "$@")
rm -rf "$DIR/screenshots" "$DIR/logs"
printf 'version:3955\npauseOnLostFocus:false\nonboardAccessibility:false\ntutorialStep:none\nguiScale:2\nnarrator:0\nsoundCategory_master:0.0\nmaxFps:60\nrenderDistance:8\nfov:0.25\nlang:en_us\n' > "$DIR/options.txt"
cat > "$DIR/kubejs/client_scripts/zz_preview.js" <<JS
const SHOTS = $SHOTS
const MC = Java.loadClass('net.minecraft.client.Minecraft')
const Screenshot = Java.loadClass('net.minecraft.client.Screenshot')
let t = 0
ClientEvents.tick(event => {
  let mc = MC.getInstance()
  if (!mc.player || !mc.getConnection()) return
  t++
  if (t == 60) mc.player.connection.sendCommand('gamemode spectator')
  let k = Math.floor((t - 200) / 100), phase = (t - 200) % 100
  if (t < 200 || k > SHOTS.length) return
  if (k == SHOTS.length) { if (phase == 0) { console.info('SNAP_DONE'); mc.stop() } return }
  let s = SHOTS[k]
  if (phase == 0) { mc.options.hideGui = true; mc.player.connection.sendCommand('tp @s ' + s[1] + ' ' + s[2] + ' ' + s[3] + ' ' + s[4] + ' ' + s[5]) }
  if (phase == 90) { Screenshot.grab(mc.gameDirectory, s[0] + '.png', mc.getMainRenderTarget(), m => {}); console.info('SNAP ' + s[0]) }
})
JS
node tools/mcplay/rcon.js "op Camera" >/dev/null
LOG=$DIR/client.log
(cd ../datacenter && ./gradlew runClient -PclientDir="$DIR" -PquickPlayServer=localhost:25598 -Pusername=Camera --console=plain > "$LOG" 2>&1) &
end=$((SECONDS + 600))
until grep -q "SNAP_DONE" "$DIR/logs/kubejs/client.log" 2>/dev/null; do
  if (( SECONDS > end )); then echo "SNAP TIMEOUT"; break; fi
  if grep -qE "BUILD FAILED|Crash report saved" "$LOG"; then echo "SNAP FAILED"; break; fi
  sleep 5
done
sleep 5
node tools/mcplay/rcon.js "deop Camera" >/dev/null
mkdir -p "$OUT" && cp "$DIR"/screenshots/*.png "$OUT/" 2>/dev/null
ls "$OUT"
