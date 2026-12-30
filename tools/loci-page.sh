#!/bin/bash
# pg.sh w171 a138 ... : fetch printed page image, 1300px high
D="$(cd "$(dirname "$0")/.." && pwd)/raw/loci/pages"; mkdir -p "$D"
for x in "$@"; do t=${x:0:1}; p=${x:1}
 if [ $t = w ]; then id=bim_early-english-books-1641-1700_compendium-theologi-_wolleb-john_1642; n=$((p+5)); [ $p -gt 258 ] && n=$((p+7)); else id=bim_early-english-books-1475-1640_medulla-s-s-theologi-_ames-william_1629; n=$((p+11)); fi
 [ -s $D/$x.jpg ] || { curl -sL -o $D/$x.jpg "https://archive.org/download/$id/page/n$n.jpg"; sips -Z 1300 $D/$x.jpg >/dev/null; }
 file $D/$x.jpg | grep -o "JPEG image" ; done
