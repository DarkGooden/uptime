#!/usr/bin/env bash
# Boots a dedicated server with a pack's mods (through the Advanced Datacenter dev environment in ../datacenter),
# waits for "Done", runs a couple of commands, and prints errors and the KubeJS log.
# Usage: JAVA_HOME=<jdk21> ./test_boot.sh <pack id>
set -uo pipefail
cd "$(dirname "$0")"
PACK=$1
DIR=$(pwd)/test/$PACK
python build.py "$PACK" --download "$DIR" >/dev/null || exit 1
rm -f "$DIR"/mods/advanced-datacenter-*.jar   # the dev environment loads the mod from source
rm -rf "$DIR/world" "$DIR/logs"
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
powershell -NoProfile -Command "Get-CimInstance Win32_Process | Where-Object { (\$_.Name -match 'java') -and \$_.CommandLine -match 'datacenter' -and \$_.CommandLine -notmatch 'GradleDaemon' } | ForEach-Object { Stop-Process -Id \$_.ProcessId -Force }" || true
sleep 3
echo "--- errors"; grep -E "/ERROR\]|Exception|Missing or unsupported" "$LOG" | grep -v "No key layers" | cut -c1-260 | head -25
echo "--- kubejs"; grep -hE "ERROR|WARN|\[Uptime" "$DIR"/logs/kubejs/server.log 2>/dev/null | cut -c1-260 | head -20
