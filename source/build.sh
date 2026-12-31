#!/usr/bin/env bash
# Rebuild one card from its source folder.
#   ./build.sh <christmas-v1|christmas-v2|new-year-2027> <output-folder> [--prep]
# --prep also rebuilds the backgrounds (bg_*.jpg) from the 4K scenes first.
# For new-year-2027 that needs the original photos in new-year-2027/photos/ (not kept in this repository).
set -euo pipefail
card=${1:?card name}; out=$(mkdir -p "${2:?output folder}" && cd "$2" && pwd); prep=${3:-}
here=$(cd "$(dirname "$0")" && pwd); dir="$here/$card"; cd "$dir"
case $card in
  christmas-v1)  title='MYC.my & YouthSocial.Asia - Christmas & New Year Postcard'
                 if [ "$prep" = --prep ]; then python3 prep.py 110; python3 prep2.py 45 0 -50 3634 1100; python3 prep2.py 916; fi;;
  christmas-v2)  title='Christmas and New Year postcard, version 2'
                 if [ "$prep" = --prep ]; then for f in land 45 916; do python3 prep.py $f; done; fi;;
  new-year-2027) title='Happy New Year 2027 postcard'
                 if [ "$prep" = --prep ]; then
                   for s in Y2 P45a P916a; do python3 frames.py scenes/$s.png scenes/${s}_f.png; done
                   for f in land 45 916; do python3 prep.py $f 0; done
                 fi;;
  *) echo "unknown card: $card" >&2; exit 2;;
esac
for f in land 45 916; do python3 card.py $f; done
node "$here/tools/export.js" "$dir" "$out"
python3 "$here/tools/finish_pdf.py" "$dir/print_raw.pdf" "$out/1-Postcard-Print-Ready-6x4-with-bleed.pdf" "$title"
echo "done: $out"
