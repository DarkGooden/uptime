#!/usr/bin/env bash
# Mining trip: visits spots on a ring around the base (and down to cave depth) gathering one ore until the bag
# holds the wanted amount of its drop, as a player would wander from cave to cave.
# Usage: tools/mcplay/mine.sh <ore filter> <drop item id> <wanted> [y levels...]
cd "$(dirname "$0")/../.."
ore=$1; drop=$2; want=$3; shift 3
ys=${*:-"40 10 -20 -45"}
have() { node tools/mcplay/rcon.js -b inv | grep -o "\"$drop\":[0-9]*" | cut -d: -f3 | head -1; }
for r in 60 110 160 220; do
  for a in 0 45 90 135 180 225 270 315; do
    for y in $ys; do
      n=$(have); n=${n:-0}
      [ "$n" -ge "$want" ] && { echo "have $n $drop"; exit 0; }
      x=$(awk "BEGIN{printf \"%d\", -10 + $r*cos($a*3.14159/180)}"); z=$(awk "BEGIN{printf \"%d\", 22 + $r*sin($a*3.14159/180)}")
      node tools/mcplay/rcon.js -b "goto $x $y $z" >/dev/null 2>&1
      out=$(node tools/mcplay/gather.js "$ore" $((want - n)) 24 | tail -1)
      echo "$x $y $z: $out"
      echo "$out" | grep -q "free slots 0" && { echo "bag full"; exit 1; }
    done
  done
done
echo "have $(have) $drop"
