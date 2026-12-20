#!/usr/bin/env bash
# One assembler job: loads the inputs ("item n" pairs), lets time pass, collects the output.
# Usage: tools/mcplay/assemble.sh <x y z> <output item> <ticks> <item n> [<item n> ...]
cd "$(dirname "$0")/../.."
pos="$1 $2 $3"; out=$4; t=$5; shift 5
for p in "$@"; do node tools/mcplay/act.js "insert $pos $p up" | tail -1 | grep -q '"ok":true' || echo "insert failed: $p"; done
node tools/mcplay/rcon.js "tick sprint $t" >/dev/null; sleep $(( t / 400 + 3 ))
node tools/mcplay/act.js "extract $pos $out 64 down" | tail -1
