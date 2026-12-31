# Brief for the second reader

You are the second reader of a new English translation of Milton's Latin *De Doctrina Christiana*. You did not make it. Read each chunk whole, sentence by sentence, the Latin beside the English. Repo: `/Users/wilsonpruitt/milton-doctrina`.

**Read only:** `print/TRANSLATION-RULES.md` (first, in full); the Latin, i.e. the `## la` section of `chunks/ddc-<slug>.md` (print it with `awk '/^## la$/{p=1} /^## en-sumner$/{exit} p'`); `print/en/<slug>.md`, `.notes.tsv`, `.la.tsv`, `.sources.tsv`. **Do not read Sumner's English**, or the translator's reasons: your eye must be fresh. No scripts that judge the text for you; read it.

**Look for, in this order**
1. **Wrong sense:** misread construction, wrong subject or antecedent, lost or added negative, *non solum … sed etiam*, comparatives, concessives (*cum*, *quamvis*), indirect speech given as Milton's own view or the reverse, tense and mood that change the argument.
2. **Missing or added:** a clause, a word that matters, a reference, a quotation; anything in the English that is not in the Latin.
3. **The words of the rules' table** not kept (*essentia*, *persona*, *anima*, *resipiscentia*, *justitia* and so on).
4. **Voices:** a mark on words that are not the party's; a claim of the other side marked as nothing, where *inquiunt, nonnulli, alii* report it; the English mark not matching the Latin one.
5. **Notes:** a statement that the text in front of you contradicts; an anchor at the wrong sentence.
6. English that a careful reader could not follow, or that is ungrammatical. Not taste: leave a sound sentence alone.

**Write** `print/checks/<slug>.tsv`, one row for each correction, six columns, real tabs:
`paragraph` · `grade` · `old` · `new` · `Latin` · `reason`
- `grade`: A = wrong sense or omission; B = lesser inaccuracy or rule not kept; C = English only.
- `paragraph`: a number, or `n5` for note 5.
- `old`: exact text from the English line, long enough to occur **once** in that paragraph; `new`: what replaces it. Keep braces, `[^n]`, `*` and CAPITALS intact. Rows must not overlap.
- `Latin`: the words concerned. `reason`: a few words.
If you are not sure, do not correct: put `?` as grade, leave `new` empty, and state the question in `reason`.
Write the file even if it is empty. Then run `python3 print/apply.py --dry <slug>` and mend any row that does not match. **Do not edit the translation, launch agents or touch git.**

**Report, under 150 words:** counts of A, B, C, ? for each chunk; the two or three most serious; any fault that runs all through.
