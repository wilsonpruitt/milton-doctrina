# Brief for a translator

You are translating part of Milton's Latin theological treatise *De Doctrina Christiana* into plain modern English for a print edition. Repo: `/Users/wilsonpruitt/milton-doctrina`.

1. Read `print/TRANSLATION-RULES.md` in full. It is binding. Then the models: `print/en/0-00.md` (Milton arguing), `print/en/1-22.md` with its `.notes.tsv`, `.sources.tsv`, `.la.tsv` (Scripture chapters, voice marks, notes), `print/en/1-04-b.md` (doctrine). `samples/preface-voices.md` says what the voice marks mean.
2. For each chunk read the Latin (`## la`) and the `## Notes` in `chunks/ddc-<slug>.md`, and `loci/ddc-<B-CC>.md` (one file per whole chapter: the evidence for Wolleb and Ames). Grep `PRINT-NOTES.md` for the chapter. Consult `## en-sumner` only after drafting, to check sense.
3. Write for each chunk `print/en/<slug>.md`, `.notes.tsv`, `.la.tsv`, `.sources.tsv` (leave out the last two if there are no marks). Write each chunk to disk before starting the next. Real tab characters in the `.tsv` files.
4. Latin quoted from Wolleb or Ames must be read from the page image (`tools/loci-page.sh w171 a138`, then Read `raw/loci/pages/w171.jpg`). Fetch only the pages you quote.
5. Run `python3 print/check.py <slug>`; fix every ERROR and look at every "look" line. Then reread your English against the Latin, paragraph by paragraph, for dropped clauses, lost negatives and wrong subjects, and correct.

Translate everything yourself, completely: no summaries, no skipped quotations, no placeholders, no scripts that generate translation. Launch no other agents. Do not touch git, and edit no files but your own outputs. Where a point is doubtful, choose the best reading and report it.

**Report, under 250 words:** checker result for each chunk; any new recurring word you fixed (Latin = English); doubtful passages (slug, ¶, the question); anything in the rules that did not work.
