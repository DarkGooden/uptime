#!/usr/bin/env bash
# The main-menu panorama of the Uptime packs, captured in game, plus screenshots of the story ruin and of the main menu.
#  1. a server of the pack (port 25597, RCON 25577) makes a fresh world with a server hall: the Advanced Datacenter
#     showcase scene (../datacenter/tools/datapacks/dcshow, its load function) closed in with walls, a ceiling and lamps.
#     The world is new, so the pack's story script also builds the ruin next to spawn (its position goes to the log).
#  2. the pack's client (test/<pack>-client, made by preview_quests.sh) opens a copy of that world, flies as a spectator
#     to the middle of the hall, saves the 6 panorama faces (screenshots at 90 degrees of field of view, no HUD) and shots of the
#     ruin, and quits.
#  3. the faces go to shared/kubejs/assets/minecraft/textures/gui/title/background/panorama_0..5.png.
#  4. the client starts again to the main menu with the pack's art (menu_art.py) and saves a screenshot of it.
# Screenshots end up in test/<pack>-client/screenshots. The game is in English.
# Usage: JAVA_HOME=<jdk21> ./panorama.sh [pack id]   (default uptime)
#   MENU_ONLY=1 skips steps 1-3; SKIP_WORLD=1 keeps the world of the last run (skips step 1)
set -uo pipefail
cd "$(dirname "$0")"
PACK=${1:-uptime}
SRV=$(pwd)/test/$PACK-pano
DIR=$(pwd)/test/$PACK-client
DEST=shared/kubejs/assets/minecraft/textures/gui/title/background
[ -d "$DIR/mods" ] || { echo "no client in $DIR: run preview_quests.sh $PACK once"; exit 1; }
export MCPLAY_RCON_PORT=25577 MCPLAY_RCON_PASS=pano

wait_log() { # file pattern timeout [fail pattern]
  local end=$((SECONDS + $3))
  until grep -qE "$2" "$1" 2>/dev/null; do
    if (( SECONDS > end )); then echo "timeout waiting for '$2' in $1"; return 1; fi
    if [ -n "${4:-}" ] && grep -qE "$4" "$1" 2>/dev/null; then echo "failed: $(grep -m1 -E "$4" "$1" | cut -c1-200)"; return 1; fi
    sleep 3
  done
}

client_files() { # the pack's own kubejs files (story script, art) in the client
  for base in shared "packs/$PACK/overrides"; do
    [ -d "$base/kubejs" ] && cp -r "$base/kubejs" "$DIR/"
  done
  rm -f "$DIR"/kubejs/client_scripts/zz_*.js
  rm -rf "$DIR/logs"
  printf 'version:3955\npauseOnLostFocus:false\nonboardAccessibility:false\ntutorialStep:none\nguiScale:2\nnarrator:0\nsoundCategory_master:0.0\nmaxFps:60\nrenderDistance:8\ngamma:1.0\nlang:en_us\nskipMultiplayerWarning:true\n' > "$DIR/options.txt"
}

run_client() { # extra gradle args...; waits for SHOT_DONE in the KubeJS client log
  local log=$DIR/client.log
  (cd ../datacenter && ./gradlew runClient -PclientDir="$DIR" "$@" --console=plain > "$log" 2>&1) &
  wait_log "$DIR/logs/kubejs/client.log" "SHOT_DONE" 900 "" || true
  grep -qE "BUILD FAILED|Crash report saved" "$log" && echo "client failed: see $log"
  sleep 8
}

if [ -z "${MENU_ONLY:-}" ]; then
 if [ -n "${SKIP_WORLD:-}" ] && [ -d "$SRV/world" ]; then
  echo "== world: kept from the last run"
 else
  echo "== world"
  mkdir -p "$SRV"
  python build.py "$PACK" --download "$SRV" >/dev/null || exit 1
  rm -f "$SRV"/mods/advanced-datacenter-*.jar "$SRV"/kubejs/server_scripts/zz_*.js   # the mod comes from source
  rm -rf "$SRV/world" "$SRV/logs"
  DP=$SRV/world/datapacks/uptimepano
  mkdir -p "$DP/data/uptimepano/function" "$DP/data/minecraft/tags/function"
  echo '{"pack":{"description":"Uptime menu panorama","pack_format":48}}' > "$DP/pack.mcmeta"
  echo '{"values":["uptimepano:load"]}' > "$DP/data/minecraft/tags/function/load.json"
  # the scene's lines with blocks the mod no longer has (crypto is shelved for now) are left out
  { grep -v "datacenter:crypto" ../datacenter/tools/datapacks/dcshow/data/dcshow/function/load.mcfunction
    echo "fill -6 200 -10 18 206 -10 minecraft:gray_concrete"     # close the hall: north wall and a ceiling with lamps
    echo "fill -6 207 -10 18 207 8 minecraft:smooth_stone"
    for x in -4 0 4 8 12 16; do for z in -8 -4 0 4; do echo "setblock $x 207 $z minecraft:sea_lantern"; done; done
    echo "time set 18000"
    echo "kill @e[type=item]"
  } > "$DP/data/uptimepano/function/load.mcfunction"
  echo "eula=true" > "$SRV/eula.txt"
  printf 'online-mode=false\nserver-port=25597\nlevel-name=world\nspawn-monsters=false\ngenerate-structures=false\nenable-rcon=true\nrcon.port=25577\nrcon.password=pano\n' > "$SRV/server.properties"
  (cd ../datacenter && ./gradlew runServer -PserverDir="$SRV" --console=plain > "$SRV/boot.log" 2>&1) &
  wait_log "$SRV/boot.log" "Done \(" 900 "BUILD FAILED|Crash report saved|Failed to start" || exit 1
  sleep 10
  node tools/mcplay/rcon.js "save-all flush" >/dev/null
  sleep 5
  node tools/mcplay/rcon.js "stop" >/dev/null
  wait_log "$SRV/boot.log" "All dimensions are saved|Stopping the server" 120 || true
  sleep 10
 fi
  RUIN=$(grep -hoE "story ruin built at -?[0-9]+ -?[0-9]+ -?[0-9]+" "$SRV/logs/kubejs/server.log" | grep -oE "\-?[0-9]+ -?[0-9]+ -?[0-9]+$")
  echo "ruin: ${RUIN:-none}"
  read -r RX RY RZ <<< "${RUIN:-0 64 0}"

  echo "== panorama"
  client_files
  rm -rf "$DIR/saves/Pano" "$DIR/screenshots"
  mkdir -p "$DIR/saves"
  cp -r "$SRV/world" "$DIR/saves/Pano"
  rm -f "$DIR/saves/Pano/session.lock"
  # shots of the ruin: [name, x, y, z, yaw, pitch] (yaw -90 looks east, at the doorway; 0 south; 180 north)
  RUIN_SHOTS="[['ruin_outside', $((RX - 7)) + 0.5, $((RY + 2)), $((RZ + 3)) + 0.5, -90, 12],
               ['ruin_inside', $((RX + 1)) + 0.5, $((RY + 1)), $((RZ + 3)) + 0.5, -90, 8],
               ['ruin_letter', $((RX + 4)) + 0.5, $((RY + 1)), $((RZ + 4)) + 0.5, 135, 25]]"
  cat > "$DIR/kubejs/client_scripts/zz_pano.js" <<JS
const PANO_MC = Java.loadClass('net.minecraft.client.Minecraft')
const PANO_SHOT = Java.loadClass('net.minecraft.client.Screenshot')
const PANO_RUIN = $RUIN_SHOTS
let panoT = 0
// a world from the dedicated server asks for a backup first (as in preview_quests.sh): load it without one
NativeEvents.onEvent('net.neoforged.neoforge.client.event.ScreenEvent\$Init\$Post', e => {
  if (String(e.getScreen()).indexOf('BackupConfirmScreen') < 0) return
  const buttons = []
  e.getListenersList().forEach(w => { if (String(w).indexOf('Button') >= 0) buttons.push(w) })
  if (buttons.length > 1) buttons[1].onPress()
})
function panoCmd(mc, c) {
  let s = mc.getSingleplayerServer()
  s.execute(() => s.getCommands().performPrefixedCommand(s.createCommandSourceStack(), c))
}
ClientEvents.tick(event => {
  let mc = PANO_MC.getInstance()
  if (!mc.player || !mc.getSingleplayerServer()) return
  panoT++
  if (panoT == 40) { panoCmd(mc, 'gamemode spectator @a'); panoCmd(mc, 'tp @a 3.5 200 0.5 0 0') }
  if (panoT == 120) panoCmd(mc, 'kill @e[type=item]')  // what the scene's setblocks dropped when the world loaded again
  // the 6 cube faces, as normal screenshots with a 90 degree field of view (the middle square of each is one face;
  // Minecraft's own panorama capture comes out black with Sodium): front, right, back, left, up, down
  if (panoT == 200) { mc.options.hideGui = true; mc.options.fov().set(90); mc.options.bobView().set(false) }
  if (panoT >= 240 && panoT < 240 + 6 * 40) {
    let f = Math.floor((panoT - 240) / 40), ph = (panoT - 240) % 40
    let rot = [[0, 0], [90, 0], [180, 0], [270, 0], [0, -90], [0, 90]][f]
    if (ph == 0) panoCmd(mc, 'tp @a 3.5 200 0.5 ' + rot[0] + ' ' + rot[1])
    if (ph == 30) { PANO_SHOT.grab(mc.gameDirectory, 'face_' + f + '.png', mc.getMainRenderTarget(), m => {}); console.info('PANO face ' + f) }
  }
  if (panoT == 500) mc.options.fov().set(70)
  let k = Math.floor((panoT - 520) / 120), phase = (panoT - 520) % 120
  if (panoT < 520) return
  if (k >= PANO_RUIN.length) { if (phase == 0 && k == PANO_RUIN.length) { console.info('SHOT_DONE'); mc.stop() } return }
  let s = PANO_RUIN[k]
  if (phase == 0) { panoCmd(mc, 'time set 6000'); panoCmd(mc, 'tp @a ' + s[1] + ' ' + s[2] + ' ' + s[3] + ' ' + s[4] + ' ' + s[5]) }
  if (phase == 100) { PANO_SHOT.grab(mc.gameDirectory, s[0] + '.png', mc.getMainRenderTarget(), m => {}); console.info('SHOT ' + s[0]) }
})
JS
  run_client -PquickPlay=Pano
  mkdir -p "$DEST"
  python - "$DIR/screenshots" "$DEST" <<'PY' || exit 1
import os, sys
from PIL import Image
src, dest = sys.argv[1:3]
for i in range(6):  # the middle square of each screenshot, at the panorama's 1024 px
    im = Image.open(os.path.join(src, f"face_{i}.png")).convert("RGB")
    s = min(im.size)
    x, y = (im.width - s) // 2, (im.height - s) // 2
    face = im.crop((x, y, x + s, y + s)).resize((1024, 1024), Image.LANCZOS)
    face.quantize(256, dither=Image.Dither.FLOYDSTEINBERG).save(os.path.join(dest, f"panorama_{i}.png"), optimize=True)  # small pack
PY
  echo "panorama -> $DEST"
fi

echo "== main menu"
client_files
cat > "$DIR/kubejs/client_scripts/zz_menu.js" <<'JS'
const MENU_MC = Java.loadClass('net.minecraft.client.Minecraft')
const MENU_SHOT = Java.loadClass('net.minecraft.client.Screenshot')
const MENU_TITLE = Java.loadClass('net.minecraft.client.gui.screens.TitleScreen')
let menuT = 0
// KubeJS's client tick needs a world: on the main menu, listen to NeoForge's own client tick
NativeEvents.onEvent('net.neoforged.neoforge.client.event.ClientTickEvent$Post', event => {
  let mc = MENU_MC.getInstance()
  if (!(mc.screen instanceof MENU_TITLE)) return
  menuT++
  if (menuT == 300) { MENU_SHOT.grab(mc.gameDirectory, 'main_menu.png', mc.getMainRenderTarget(), m => {}); console.info('SHOT main_menu') }
  if (menuT == 340) { console.info('SHOT_DONE'); mc.stop() }
})
JS
run_client
rm -f "$DIR"/kubejs/client_scripts/zz_*.js
ls "$DIR/screenshots"
