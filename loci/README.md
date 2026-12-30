# Milton read against Wolleb and Ames

One file per chapter, `ddc-B-CC.md`: PLAN §13.2 step 2, the evidence the loci panels and our own notes will rest on.
Map of all 50 chapters: `index/loci-map.tsv`. Its `frame` column is **provisional**, made from openings and shared verses;
only the chapters with a file here have been read through.

**Texts.** Wolleb = *Compendium*, Cambridge **1642** (`raw/loci/wolleb-la-1642.txt`; scan leaf = page + 5).
Ames = *Medulla*, London **1629** (`ames-la-1629.txt`; scan leaf = page + 11).
English from the keyed 1650 Ross and 1642 *Marrow* (`raw/loci/txt/`, made by `tools/loci-text.py`).
- ⚠ **Do not use the 1657 Latin Wolleb.** Its title page says it was enlarged from Alexander Ross's annotations. In Ross's
  English his additions are marked `A. R.`; the rest of the small type in I.30 is Wolleb's own, checked against 1642.
- We do not know which edition Milton used. These are witnesses to the wording, not his copies.

**Marks.** TAKES (the same words) · ADAPTS (his matter, changed) · BREAKS (contradicts it) · SILENT (left out) · OWN (in neither book).
**P** = Latin checked on the page image; **O** = Latin seen only in scan text; **E** = seen only in the English.

A shared Bible verse proves nothing alone. Claim a borrowing only on shared words, a shared order, or a run of rare verses.
`tools/loci-overlap.py 1-22 w-1-30` lists the shared verses for any pair.
