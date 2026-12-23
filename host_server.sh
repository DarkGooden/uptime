#!/usr/bin/env bash
# Runs a pack's server for playing with friends: real accounts (online-mode), whitelist on, the world kept between
# runs in test/<pack>-host. Port 25565 on this machine only; reach it from outside through a tunnel such as playit.gg
# so the home IP stays private. Stays in the foreground; the log goes to test/<pack>-host/boot.log.
# Usage: JAVA_HOME=<jdk21> ./host_server.sh <pack id> [--fresh]
# DATACENTER_DIR=<dir> runs the mod from another checkout, e.g. a worktree at the released tag, so work on ../datacenter
# never touches the running server.
# Add players with "whitelist add <name>" in the server console (or ops.json/whitelist.json before starting).
set -uo pipefail
cd "$(dirname "$0")"
PACK=$1
FRESH=${2:-}
DIR=$(pwd)/test/$PACK-host
mkdir -p "$DIR"
python build.py "$PACK" --download "$DIR" >/dev/null || exit 1
rm -f "$DIR"/mods/advanced-datacenter-*.jar   # the dev environment loads the mod from source
rm -f "$DIR/kubejs/server_scripts/zz_playtest.js" "$DIR/kubejs/server_scripts/zz_questcheck.js"
[ "$FRESH" = "--fresh" ] && rm -rf "$DIR/world"
echo "eula=true" > "$DIR/eula.txt"
if [ ! -f "$DIR/server.properties" ]; then
  printf 'online-mode=true\nserver-ip=127.0.0.1\nserver-port=25565\nlevel-name=world\nspawn-monsters=true\nwhite-list=true\nenforce-whitelist=true\nmotd=%s\nmax-players=10\nview-distance=10\n' \
    "$(python -c "import json;print(json.load(open('packs/$PACK/pack.json'))['name'] + ' ' + json.load(open('packs/$PACK/pack.json'))['version'])")" \
    > "$DIR/server.properties"
fi
cd "${DATACENTER_DIR:-../datacenter}" && exec ./gradlew runServer -PserverDir="$DIR" > "$DIR/boot.log" 2>&1
