# Milton read against Wolleb and Ames

One file per chapter, `ddc-B-CC.md`: PLAN §13.2 step 2, the evidence the loci panels and our own notes will rest on.
Map of all 50 chapters: `index/loci-map.tsv`. Its `frame` column is **provisional**, made from openings and shared verses;
only the chapters with a file here have been read through; where a file and the map differ, the file is right.

**Texts.** Wolleb = *Compendium*, Cambridge **1642** (`raw/loci/wolleb-la-1642.txt`; scan leaf = page + 5 to p. 258, **page + 7 from p. 259**, because pp. 257–8 are printed twice).
Ames = *Medulla*, London **1629** (`ames-la-1629.txt`; scan leaf = page + 11).
English from the keyed 1650 Ross and 1642 *Marrow* (`raw/loci/txt/`, made by `tools/loci-text.py`).
- ⚠ **Do not use the 1657 Latin Wolleb.** Its title page says it was enlarged from Alexander Ross's annotations. In Ross's
  English his additions are marked `A. R.`; the rest of the small type in I.30 is Wolleb's own, checked against 1642.
- We do not know which edition Milton used. These are witnesses to the wording, not his copies.

**Marks.** TAKES (the same words) · ADAPTS (his matter, changed) · BREAKS (contradicts it) · SILENT (left out) · OWN (in neither book).
**P** = Latin checked on the page image; **O** = Latin seen only in scan text; **E** = seen only in the English.

A shared Bible verse proves nothing alone. Claim a borrowing only on shared words, a shared order, or a run of rare verses.
`tools/loci-overlap.py 1-22 w-1-30` lists the shared verses for any pair.

## How to do the next chapter

0. **Read the notes in `chunks/ddc-B-CC.md` first.** Sumner and the 1825 Latin sometimes name the source already (I.xxv ¶26 did).
1. `python3 tools/loci-milton.py 1-10` prints Milton's Latin with the quotations cut short.
2. Read the Wolleb and Ames chapters named in `index/loci-map.tsv`, in `raw/loci/txt/`. Read them whole.
3. `grep` the chapter in `index/loci-phrases.tsv` for shared wording, and run `tools/loci-overlap.py` for shared verses.
4. The notes alone: `tools/loci-notes.sh 1-26`. A phrase in a partner text, with its page image: `tools/partner-page.py <archive-id> <regex> --get`.
   Latin of a page: `python3 tools/loci-page-text.py w171 a138-140`. Page image: `tools/loci-page.sh w171`, into `raw/loci/pages/`. **Look at the page before marking P.**
5. Write `loci/ddc-B-CC.md`: one line, the table, what is silent, the panel line. Commit.

**Done: all 50 chapters** (2026-12-30). **What it adds up to: [`FINDINGS.md`](FINDINGS.md).** In Book II long paragraphs of Ames were read in shortened form, as each file says.
**Next:** Milton's *Logic*; Kelley and Oxford VIII; then the panel lines go into the chunk headnotes in place of `Loci: pending M4`.

**Not yet done anywhere:** Kelley (Yale VI) and Oxford VIII, before any of this is printed as a discovery. Milton's *Logic* (1672).

## Other partners in the argument (pulled 2026-12-30)

In `raw/loci/partners/`, scan text only and rough: **they read the long s as f**, so search with s and f treated alike. Check a page image before quoting.

| Text | Why | Checked against Milton |
|---|---|---|
| **Placæus**, *Disputationes de testimoniis … e Veteri Testamento*, Saumur 1651 | Named at I.v h ¶¶2, 4. The Old Testament proofs of the Son's deity, against Socinus | **Yes.** His argument from Mal. iii. 1 and John the Baptist, as Milton reports it |
| **Polanus**, *Syntagma*, 1655 printing | Quoted at I.xxvii b ¶¶15–16. The big system; first place to look for what is "in neither book" | **Yes.** VI.10, pp. 633–4 (leaves n690–691): not one sentence but the whole case, eleven "Antinomian" arguments and his answers |
| **Milton**, *Artis Logicæ*, 1672 | Third loci source (ruled) | Opened, not yet searched |
| **Selden**, *Uxor Ebraica*, 1646 | Named at I.x c ¶7, on Deut. xxiv | Yes: the discussion is at p. 460 |
| **Beza**, New Testament with notes, Cambridge 1642 (and 1588) | Named 9 times, once for the book below | **Yes** at 2 Cor. v (I.xiii ¶17); he says half of what Milton cites him for. The other notes not yet searched |
| **Beza**, *Tractatio de Polygamia* (1587 printing, and a second copy) | "*At, inquit Beza*", I.x b ¶12. Written against **Ochino**, whose arguments it quotes | **Yes**, 2 Sam. xii. 8 and incest |
| **Cameron**, *Opera*, 1658 | Named at I.xxvii b ¶13, on the whole Law abolished | **Yes, found:** on Matt. xvi. 18–19, pp. 10–11 (leaves n46–47). He keeps the moral Law as a rule. **Also found:** his argument against soul-sleep (I.xiii), in the lectures on Matthew |
| **Zanchius**, *Opera* I, 1619 | Named 4 times; long quotation at I.xiv ¶18 | **Yes, found.** I.xiv ¶18 is Part II, Book II, ch. VII, col. 416 (leaf n234), as Milton says. The next column has a view like Milton's own. The other three places are in **other volumes** (Ephesians commentary; *De fine sæculi*, "tom. vii"), not on disk |
| **Remonstrants**, *Acta et scripta synodalia*, 1620 | *Theologi remonstrantes*, named with approval at I.xxv ¶26 (Sumner cites it) | **Yes, found**: *De Perseverantia*, pp. 323–4, 330. Google Books PDF, supplied by Wilson; no archive.org copy, so **not in `fetch-loci.sh`** |
| **Remonstrants**, *Apologia*, 1630; **Episcopius**, *Opera*, 1678 | The same party, for comparison | Searched for 1 John iii. 9: not the source |
| **Acts of the Synod of Dort**, 1620 | For the list of complaints at I.iv c ¶2 | **Not found yet** |

Already to hand: the Junius–Tremellius Bible (`tools/fetch-jt.sh`), whose notes he argues with at I.x; the Latin Fathers, in `~/patrologia/sources/pl`.
**Not pulled, because he does not name them:** the Racovian Catechism, Crell, Episcopius, Curcellæus. He says in the Epistle that he had read no
heretics; they matter for comparison, not as partners. Bucanus is named by the 2007 book only.

**Read the Latin before quoting a word.** At I.x the English Wolleb has "indissoluble" and the English Ames "individual"; both Latins say *individua*.
