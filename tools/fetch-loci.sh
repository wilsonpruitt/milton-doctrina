#!/bin/bash
# fetch-loci.sh — pull the Wolleb and Ames compendia into raw/loci/ (gitignored, regenerable).
#
# PLAN §6.2: DDC's skeleton follows the Reformed scholastic loci tradition, and specifically
# these two. Milton's originality is visible as DEVIATION from a template he is otherwise
# following, so the loci panel needs both the Latin Milton would have known and the period
# English a reader can check.
#
# ⚠ These are OCR of 17th-century printing: long-s, broken sorts, heavy noise. Same rule as
# the Milton volumes (CONVENTIONS §2) — a FINDING AID ONLY. Use them to locate a locus and to
# read structure and sequence. §6.2's warning stands: assert a verbal dependence only where you
# have checked both texts at the page image, never off this OCR.
#
# Page images, when a claim needs one:  https://archive.org/download/<id>/page/n<LEAF>.jpg
# Leaf offsets are NOT calibrated for these four — calibrate before citing a page (STRUCTURE.md).
set -e
cd "$(dirname "$0")/../raw"
mkdir -p loci && cd loci

fetch () {  # fetch <local-name> <archive-identifier>
  local n=$1 id=$2
  [ -s "$n.txt" ] && { echo "  have  $n"; return; }
  curl -sL --max-time 120 -o "$n.txt" "https://archive.org/download/$id/${id}_djvu.txt"
  [ -s "$n.txt" ] || { rm -f "$n.txt"; echo "  FAIL  $n  ($id)"; return 1; }
  echo "  got   $n  $(du -h "$n.txt" | cut -f1)  <- $id"
}

echo "Wolleb, Compendium Theologiae Christianae"
fetch wolleb-la-1657 bim_early-english-books-1641-1700_compendium-theologi-chr_wolleb-johann_1657
fetch wolleb-la-1642 bim_early-english-books-1641-1700_compendium-theologi-_wolleb-john_1642   # BEFORE Ross: use this one. The 1657 has Ross's annotations worked in.
fetch wolleb-en-1660 abridgmentofchri00woll        # Ross's English; §6.2 names the 1650, this is a later printing
echo "Ames, Medulla Theologica / The Marrow of Sacred Divinity"
fetch ames-la-1656   guilielamesiimed00ames
fetch ames-la-1629   bim_early-english-books-1475-1640_medulla-s-s-theologi-_ames-william_1629
fetch ames-la-1630   bim_early-english-books-1475-1640_medulla-s-s-theologia_ames-william_1630
fetch ames-en-1639   marrowsacdi00ames             # §6.2 names the 1642; the 1639 is the same translation
echo "EEBO-TCP keyed texts (PRIMARY for English, PLAN §13) -> raw/loci/tcp/"
mkdir -p tcp
for id in A96805 A25291 A66823; do   # Wolleb 1650 (Ross), Ames Marrow 1642, Wolleb 1660 (worse, kept for reference)
  [ -s "tcp/$id.xml" ] && { echo "  have  tcp/$id.xml"; continue; }
  curl -sL --max-time 120 -o "tcp/$id.xml" "https://raw.githubusercontent.com/textcreationpartnership/$id/master/$id.xml"
  [ -s "tcp/$id.xml" ] && echo "  got   tcp/$id.xml" || { rm -f "tcp/$id.xml"; echo "  FAIL  tcp/$id.xml"; }
done
echo "Page-by-page scan text (tools/loci-phrases.py, loci-page-text.py) -> raw/loci/xml/"
mkdir -p xml
for pair in "w1642 bim_early-english-books-1641-1700_compendium-theologi-_wolleb-john_1642" "a1629 bim_early-english-books-1475-1640_medulla-s-s-theologi-_ames-william_1629"; do
  n=${pair%% *}; id=${pair#* }
  [ -s "xml/$n.xml" ] && { echo "  have  xml/$n.xml"; continue; }
  curl -sL --max-time 300 -o "xml/$n.xml" "https://archive.org/download/$id/${id}_djvu.xml" && echo "  got   xml/$n.xml"
done
echo "Authors Milton names or argues with (loci/README.md) -> raw/loci/partners/"
mkdir -p partners && cd partners
# The 1863 Mitford edition of the Logic, clearer to search (long s read as f): worksinverseandp07miltuoft, lines 74-9000 of the djvu text, saved as milton-logic-1863.txt
fetch milton-logic-1672  bub_gb_cSvab-1kMDUC
fetch placaeus-1651      bub_gb_r21H-DFmpHQC
fetch polanus-1655       bim_early-english-books-1641-1700_polanus-armandus-_1655_ia40330110-47
fetch zanchius-1-1619    bub_gb_yz4ZdIFUo60C
fetch selden-uxor-1646   bim_early-english-books-1641-1700_uxor-ebraica-_selden-john_1646
fetch beza-nt-1642       bim_early-english-books-1641-1700_jesu-christi-domini-nost_beze-theodore-de_1642
fetch beza-nt-1588       testamentvmnovvm00bzet
fetch beza-polygamia-1587 bim_early-english-books-1641-1700_beza-theodor_1587_0
fetch beza-polygamia-b   bub_gb_yH8Nw9n_gAMC
fetch cameron-1658       ioannisca00came
fetch dort-1620          bub_gb_NVMmuCcrZ5kC
fetch remonstrant-apologia-1630 ita-bnc-mag-00002734-001
fetch episcopius-opera-1678 bim_early-english-books-1641-1700_opera-theologica-_episcopius-simon_1678_0
cd ..
echo "done — raw/loci/"
