#!/usr/bin/env bash
# Runs a pack's server for playtesting with the /dcbot bot (driven over RCON by tools/mcplay, the playtest MCP).
# Like test_boot.sh, but the world is kept between runs (unless --fresh), RCON is on and the bot commands are enabled.
# Stays in the foreground until the server stops; the log goes to test/<pack>-play/boot.log.
# Usage: JAVA_HOME=<jdk21> ./play_server.sh <pack id> [--fresh] [rcon port] [rcon password]
set -uo pipefail
cd "$(dirname "$0")"
PACK=$1
FRESH=${2:-}
PORT=${3:-25575}
PASS=${4:-dcbot}
DIR=$(pwd)/test/$PACK-play
mkdir -p "$DIR"
python build.py "$PACK" --download "$DIR" >/dev/null || exit 1
rm -f "$DIR"/mods/advanced-datacenter-*.jar   # the dev environment loads the mod from source
rm -f "$DIR/kubejs/server_scripts/zz_playtest.js" "$DIR/kubejs/server_scripts/zz_questcheck.js"
[ "$FRESH" = "--fresh" ] && rm -rf "$DIR/world"
rm -rf "$DIR/logs"
# the bot commands are off unless [dev] botCommands = true (the pack's own config has no [dev] section)
CFG=$DIR/config/datacenter-common.toml
mkdir -p "$DIR/config"
touch "$CFG"
python - "$CFG" <<'PY'
import re, sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if re.search(r"(?m)^\s*botCommands\s*=", s):
    s = re.sub(r"(?m)^(\s*botCommands\s*=\s*).*$", r"\1true", s)
else:
    s = s.rstrip() + "\n\n[dev]\n\tbotCommands = true\n"
open(p, "w", encoding="utf-8").write(s)
PY
echo "eula=true" > "$DIR/eula.txt"
printf 'online-mode=false\nserver-port=25598\nlevel-name=world\nspawn-monsters=false\nenable-rcon=true\nrcon.port=%s\nrcon.password=%s\nbroadcast-rcon-to-ops=false\n' \
  "$PORT" "$PASS" > "$DIR/server.properties"
cd ../datacenter && exec ./gradlew runServer -PserverDir="$DIR" > "$DIR/boot.log" 2>&1
