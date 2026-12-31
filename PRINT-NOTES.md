# Notes and directions for a print edition

**Part A:** Campbell et al. 2007. **Part B:** Hale 2019, including corrections to Part A.

Written 2026-12-29, after reading all seven chapters of Campbell, Corns, Hale & Tweedie, *Milton and
the Manuscript of De Doctrina Christiana* (Oxford, 2007), and testing its claims against our own
transcription and the 1825 page images. "p." alone means a page of that book. "La" and "En" mean the
printed pages of the two 1825 volumes.

The book is in copyright. As PLAN §6.3 says: cite it by author and page, never quote or closely
paraphrase it. Nothing below is print copy. Each row is a proposal, with its home paragraph, so that
a note can be numbered and anchored when it is written.

Nothing here has been applied. No chunk, ledger or plan file was changed.

---

## 1. Gaps in our own text, found on the way

**1.1 Milton's Epistle was not in the edition (✅ fixed 2026-12-29, `ddc-0-00`).** La 1–6 (pdf 17–22) and En from about pdf 57 carry
*Joannes Miltonus Anglus Universis Christi Ecclesiis*, the opening letter on his method, his freedom
of inquiry and heresy. Our first chunk starts at La 7, and no chunk contains it. It needs both layers,
Sumner's notes and a headnote. The I.v-a headnote already refers to it ("the treatise's opening
epistle was the first"). About 1,500 words of Latin. **Do this first, for the site as well as print.**

**1.2 The Latin volume has an *Addenda et Corrigenda* leaf that we never used.** La pdf 561, after the
index. STRUCTURE.md records only the English volume's. It has 17 entries, and Sumner corrects himself
in them. Our text prints the uncorrected readings, and the chunk notes do not say so:

| La | 1825 text | Sumner's correction | chunk |
|---|---|---|---|
| 41 l.3 | dilecti dilecturi | better without *dilecti* | 1-04-b ¶2 |
| 57 l.23 | eandem | *eadem* | 1-05-a ¶1 |
| 60 n.6 | (his *parem* conjecture) | cites support overleaf | 1-05-b ¶7 |
| 65 l.15 | paret | *Patre* | 1-05-c ¶6 |
| 94 l.10 | Domini scilicet Patris | *Dono* | 1-05-i ¶1 |
| 117 n.7 | Quicquid incertum est | *Quid, quod incertum … significet?* | 1-06-b ¶2 |
| 128 l.24 | compingi ex multis tanquam ex nihilo | *compingi ex nihilo tanquam ex multis* | 1-07 ¶11 |
| 132 l.1 | CREATIONE | *CREATIO* | 1-07 ¶17 |
| 166 l.27 | pro adulterio | *adulterino*; blames the scribe | 1-10-b ¶8 |
| 176 l.7 | finis aut primarius | *finis unicus aut primarius* | 1-10-c ¶5 |
| 254 l.14 | quæ (probably *fides implicita, quæ cæco assensu creditur*) | *qua* | 1-20 (confirm line on plate) |
| 384 n.2 | quidem | *quidam* | 1-33-b, note |
| 389 l.13 | datur | *datus* | 2-01 ¶6 |
| 395 l.1 | Bonorum opera causa | *operum* | 2-02 ¶1 |
| 451 l.13 | septenario teneamur; teneamur numero | *septenario teneamur numero* | 2-07 ¶15 |
| 496 n.5 | intercessit | *intercepit* | 2-13, note |
| 531 l.7 | ab id laudatos | *ob* | 2-17 |

Two of these change a ledger entry. The I.vi-b Latin note (La 117) says Sumner "leaves the remedy to
others", but here he supplies the remedy in Latin. The *dilecti* and *eandem* rows say there is no
Latin note, and this leaf is one. The four conjectures (41, 57, 128, 166) belong in
`tools/sumner-interventions.tsv`. The plain misprints (132, 389, 395, 451, 531) do not.

The English leaves (En pdf 769–771) also need reading from the plate. The OCR is poor. They add
Milton parallels and one retranslation, at En 291, of the penitent thief and *noxa*.

**1.3 The facsimile plates are found.** They are at the **front** of the Latin volume, pdf 14 and 16,
not the tail as PLAN §2 and STRUCTURE.md suppose. See §3.1.

**1.4 Three slips in PLAN.md.** §6.2 puts divorce and polygamy in II.xv; they are in I.x. §2 and §3 end
the Latin at p. 524; it ends at 536. §9 says there is no Greek or Hebrew problem; the two text layers
hold about 435 runs of Greek and 63 of Hebrew, so print needs a font for both.

---

## 2. Proposed new notes

### 2a. Text: the manuscript against the 1825

Chapter 6 of the book quotes Hale's transcription of the manuscript directly. I compared some 30 of
its Latin quotations with our text. Most agree word for word, which is good evidence for the 1825. The
differences fall into two groups.

**Strong: the book discusses the manuscript reading itself.** The 1825 changed these without saying so.

| Home | Manuscript | 1825 | Source |
|---|---|---|---|
| II.xvii ¶25, La 533 | *undiquaque* | *undequaque* (plate checked) | p. 135 |
| II.xvii ¶29, La 535 | *Cananias* | *Chananias*, the Bible's spelling (plate checked) | pp. 133–4 |
| I.xxvi ¶12, La 296 | first *potissimum* ("chiefly"), altered to a very large *Duntaxat* ("only") | ISRAELITIS DUNTAXAT, no note | pp. 42–3, 134 |
| I.iv ¶10, La 54 | *corruentum* | *cor autem* | p. 34 |
| I.v-e ¶4, La 75 | *errare* | *orare* | p. 34 |
| I.iv, MS p. 28 | *gloriæ* | *gratiæ* (locate) | p. 34 |
| MS p. 137 | *cœcorum* | *cœlorum* (locate, I.viii or I.ix) | p. 34 |

The best of these is **I.xxvi**. The change from "chiefly Israel" to "Israel alone" is Milton
sharpening a doctrine, and the reader can watch it happen. It also carries the chapter's argument.

The four p. 34 readings are slips by the copyist Skinner that Sumner corrected. The book counts 27
such corrections in Skinner's pages and four in Picard's. Our ledger holds only what Sumner admitted
in print, so these need a separate file or a new `kind`.

**Weak: the book's quotation merely differs.** It has misprints of its own, so do not print these
without a second witness (Oxford VIII or images of the manuscript).
Epistle, La 5: *cuiusque* against *cujuscunque*. I.v-d ¶3: *proximo* against *proxime*, and no *etiam*
after *Beza*. II.xvii ¶25: *respub.* against *respublicas*.
Two I would reject as the book's own errors: *domum Dei* (p. 152, where its own translation says
"gift") and *in ditione ecclesiasticis* (p. 141, which does not construe).

**From the facsimile plate, with no secondary source needed:**
- II.vii ¶22, La 454. In the manuscript *Gomarum* is written above the line with a caret. The 1825 sets
  it as sixth in the list with no sign that it was added. The names are in a much larger script,
  which is what the 1825's capitals represent.
- Scripture references are in arabic figures (*Exod 32 5*; *Deut. 4. 15, 16*). The roman numerals
  throughout the 1825 are the printer's or Sumner's.

### 2b. Structure: signs that the treatise is unfinished

| Home | Note | Source |
|---|---|---|
| I.xi ¶34, La 187 | Milton promises to treat mortal and venial sin "in another place". Kelley could not find it, and the book takes it as proof the work is unfinished. | p. 68 |
| I.xxii end; I.xxv end | The manuscript marks the end of a "fourth part" at both places, in different hands. A division into ten parts was tried and cancelled. The 1825 prints no trace. | p. 66 |
| I.xxix–I.xxxiii | These five chapters do not fit the branching outline that governs the rest. I.xxxi ¶1 picks up from I.xxix as if I.xxx were not there. | pp. 66–8 |
| I.xxx ¶1 | A possible reason for the place of I.xxx: Ames also puts Scripture between the extraordinary and ordinary ministers. Check in the 1642 Ames. | p. 67 |

### 2c. Loci: Wolleb and Ames (feeds PLAN §6.2)

| Home | Note | State |
|---|---|---|
| I.xxii ¶16, La 273 | On imputed righteousness Milton takes over Wolleb I.30 nearly word for word, then turns mild criticism into scorn: *absurdissimum*. **The best single example of the method.** | Confirmed in the 1642 Latin, pp. 174–5, page images. Book: pp. 128–9 |
| I.xxii throughout; II.i ¶¶3, 6 | The definition of justification spliced from Wolleb and Ames; the Father for the Trinity; Wolleb's own canons as the target; good works "as the Law prescribes" struck out. | **Ours**, page images checked 2026-12-30: `loci/ddc-1-22.md`. Check against Kelley and Oxford VIII. |
| I.vi-b ¶¶2–11 | The texts for the Spirit's deity follow Wolleb I.2: Acts v; 1 Cor. ii. 10; the works; Matt. xxviii. 19; 2 Cor. xiii. 13; Rev. i. 4. | **Corrected 2026-12-30: the source is Ames I.5 (theses 17–20), not Wolleb.** Ames has the "temple" texts and the rest in Milton's order; Wolleb has only some. Book: p. 107. See `loci/ddc-1-06.md`. |
| I.x-b ¶2, La 163 | Milton refuses the words "one man and one woman", "as most define it". That is Wolleb's wording. | **Ours, not the book's**: Wolleb, on marriage, "of one Male and one Female; hence Bigamie and Polygamie are condemned". |
| I.xvi-a ¶17, La 225 | Christ's human nature is in one place, not everywhere. The book names Bucanus as company. | p. 104 |
| Book II generally | The virtues and their opposites rest on Aristotle's *Ethics*. | p. 151 |

### 2d. A layer we have not named: Milton's own *Logic*

The book's most useful argument for annotation is that Milton's *Artis Logicæ* (1672) lies behind most
of his heterodox positions (ch. 5). Sumner saw some of this and already quotes it at I.ii, I.iii, I.v,
I.vii and II.vii. These would be new:

| Home | *Logic* | The link | Source |
|---|---|---|---|
| I.v-c ¶5 (John xvii. 3) | II.3 | "the only true God": Milton attacks Keckermann for exempting Son and Spirit from *only* | pp. 103–4 |
| I.vii ¶4 | I.4 | the Son as instrument, a lesser cause | p. 109 |
| I.x-b ¶4 | relatives | one husband, many wives, as one father, many sons | p. 119 |
| I.xiii ¶6 | II.4 | "the dead *are not*" taken to mean they do not exist | p. 118 |
| I.xvi-a ¶17 | II.9 | the faulty syllogism on "the right hand of God" | p. 104 |
| II.i ¶6 | I.7 | faith is the *form* of good works; the definition is repeated verbatim | pp. 111–12 |

**All six checked on the 1672 pages, 2026-12-31 (`loci/logic.md`).** Four stand; the Son as instrument stands in part, and belongs to I.vii ¶5; "the dead are not" is only a grammar example. The claim that the *Logic* lies behind "most" of his heterodox positions is more than the pages show. The best twenty finds are now notes in `print/en/`.

The *Logic* is in the public domain. Quote it from the 1672 text, not from this book. Its date is
unknown, so a note may say the two agree but not that one caused the other (p. 160).

### 2e. Language

- ***Duntaxat*** ("only"). The word is in the treatise's own subtitle, and the book treats it as
  Milton's signature: over 100 uses, rare in Ames and Wolleb (pp. 139–41). **Our count is 117, all but
  one in his own prose.** One note at the subtitle, with a cross-reference at I.xxxii ¶16, where two
  close a run of four limiting words.
- ***Conjugium* and *matrimonium*** in I.x. *Matrimonium* appears only where he argues for polygamy and
  divorce, never in the plain account of marriage (pp. 78–9). **Our text confirms it paragraph by
  paragraph.** *Matrimonium* is also the word of his other Latin works. **But see B1: the words differ in meaning.**
- **I.v-e ¶2** *mittentis me* and **I.v-j ¶7** *hoc æqualia esse*: Milton leaves Beza's Latin and
  translates the Greek himself (pp. 132–3).
- **I.x-b ¶7** *postliminio*: a legal word for returning exiles, used to wave Malachi away (p. 137).

---

## 3. Directions for the print edition

**3.1 Open with the facsimiles.** They are public domain and already on disk. One shows the treatise
in Skinner's hand (top) and Picard's (below). The other has the sonnet "Methought I saw my late
espoused saint", which the book assigns to **Picard** (p. 31), so the reader sees the scribe of the
treatise also writing out the poem. The treatise plate has no *Milton* at the head, and the book uses
that as evidence that the name was added later (p. 2; but see B1). Rescan or find a better copy: ours is
adequate for reading, not for reproduction.

**3.2 Plan three volumes, not two.** PLAN §9 splits at the two Books. At about 400 words a page,
with English longer than Latin and so setting the length of each opening:

| Volume | Contents | Latin / English words | Rough pages |
|---|---|---|---|
| 1 | Epistle, I.i–I.xiii | 63k / 95k | 570–620 |
| 2 | I.xiv–I.xxxiii | 55k / 79k | 440–480 |
| 3 | Book II, indexes | 43k / 61k | 420–470 |

Book I alone would pass 1,000 pages, over the 828-page limit of our KDP margin table. **These are also
the manuscript's own three volumes as now bound** (pp. 39, 41), so the division has a reason a reader
can be told. The cost is that volume 1 carries most of the famous heterodoxies, *De Filio Dei* included, and is the thickest.

**3.3 Put a hand-and-layer line at the head of each chapter.** It is one line. The data is a table of facts, cited to the book:

- Epistle and I.i–I.xiv: Skinner's fair copy, probably made after Milton's death (p. 35). Earlier revisions are hidden.
- I.xv–II.xvii: Picard, with later hands in the margins.
- I.xv–I.xxvii: mixed paper, so leaves were replaced (p. 49). From I.xxviii on, almost all one stock.
- II.vii: Skinner recopied MS pp. 571–4, and pp. 575–8 are substituted leaves (p. 58).
- II.ix: recopied whole, plain, near press-ready, and still being added to (pp. 55–8).

This matters most at I.v. **The chapter everyone will read survives only in the copy of a man whose
Latin was shaky** (pp. 34–5), and the edition should say so there.

**3.4 Print Sumner's text, with a short list of readings at the back.** One table per volume: the
Corrigenda (§1.2), Sumner's admitted changes (the ledger) and the known silent ones (§2a). Keep the
1825 reading in the text and put a numbered marker at each place. Call it "selected readings", never a
collation.

**3.5 Write a new introduction in four parts.** How the parcel travelled (Skinner, Elsevier, Pepys,
Williamson, the cupboard); how a blind man wrote it, one chapter-booklet at a time; what kind of book
it is; how far it explains *Paradise Lost*. The first is a real story, and the
letters are in public archives. On the last, the book is cautious: work stopped about 1660, so
the poem may differ because Milton had moved on (pp. 158, 161). Sumner's notes set the two side by
side constantly, so the reader needs that warning at the start.

**3.6 Say one thing about Curcellæus.** Sumner cites him often. The book says such parallels come from
common sources, since his work on the Trinity appeared only in 1659 (p. 115). A general note should
say that Sumner's citations show likeness, not borrowing. The sequel is worth a line: Elsevier's reader,
who advised against printing, was the Remonstrant Limborch (p. 7).

---

## 4. What the book cannot settle

- It is from 2007. The Oxford edition it announces (vol. VIII, 2012) is the authority on every reading
  in §2a. **Check the seven strong readings against it before printing any.** A library copy would do.
- Its page references to the Columbia edition contain at least one error (p. 34 puts MS p. 137 in the
  wrong volume). Confirm each location in our text.
- Its view that Milton was typical of his genre (pp. 160–1) is an argument, not a consensus. Attribute it.

## 4a. Reading still to do before the notes are written

- **On disk:** Dobranski and Rumrich, *Milton and Heresy*; Poole, *Milton and the Idea of the Fall* (I.x-I.xii);
  Lewalski, *Life of John Milton*.
- **To get, essential:** Oxford *Complete Works* VIII (2012), text and commentary; Yale *Prose* VI (1973), Kelley's notes.
- **To get, probably:** Jason Kerr's book on *De Doctrina* and *Paradise Lost* (Oxford, about 2023; from memory,
  confirm title and date), and the articles listed at the end of Part B.

## 5. Order of work (reset by Wilson, 2026-12-29)

1. ✅ **The Epistle.** Transcribed 2026-12-29 as `chunks/ddc-0-00.md`, both layers plate-verified. Pushed 2026-12-30; not yet deployed.
2. **Wolleb and Ames, read through against Milton, before we write any notes of our own** (PLAN §13), with the *Logic*
   as third source. Compare phrase by phrase, not only topic by topic (B6).
3. Both Corrigenda leaves, read from the plates and logged.
4. The remaining secondary reading (§4a), and Oxford VIII for the §2a readings.
5. Our own numbered notes, marker and note written together. The Epistle is the pilot.
6. Size the volumes from an annotated, typeset sample: I.v-a (plain prose) and I.vii (heavy notes).

## 6. Decisions

1. **Three volumes** (I.i–I.xiii with the Epistle; I.xiv–I.xxxiii; Book II). Ruled by Wilson, 2026-12-29.
2. **The print edition carries our own notes, not Sumner's.** Ruled by Wilson, 2026-12-29: use what is
   helpful in Sumner, but Milton scholarship has moved a long way since 1825. How that would work (proposed):
   - One numbered series in our words. Where a note rests on Sumner's find, credit him: "(Sumner)".
   - Sumner's 516 notes (473 English, 43 Latin, about 42,000 words), sorted roughly by keyword; types overlap:
     **314 give a parallel from Milton's own verse or prose.** Keep the best as short references, checked
     against a modern text, and print the lines only where they matter. **About 50 concern the text.** Keep all of
     substance, in the readings table (§3.4). **About 85 cite divines and critics.** Mostly drop, except where one
     shows how 1825 received the book.
   - Sumner's notes stay complete on the site, which remains the 1825 record. A print note may point there.
   - Modern scholarship is cited by author and page, never quoted at length.
   - §3.2's page estimates assumed his notes in full. Re-estimate once a sample chapter is annotated.
4. **OPEN: the voices, and the translation** (raised by Wilson, 2026-12-30). The book is a workbook in the form of a disputation, and Sumner
   gives every speaker one voice: the opponent's *inquis* ("you say") becomes "it will be objected", and passages from Wolleb and Ames read like
   Milton. Sample: `samples/i-22-voices.html` (I.xxii: Latin marked by voice, new translation, Sumner; built by `samples/build.py`). To decide:
   a new translation for print, or Sumner with marks; which voices to mark.
   ***Justitia*: RULED by Wilson, 2026-12-30.** No fixed English. It falls under his "dikaisune rule" (Jeong, ruling 9): choose "righteousness" or
   "justice" by context, and footnote the word at its first use in each chapter and wherever it leans the other way. *Justus* is kept as "just"
   (our choice, to be confirmed) so that the link with *justify* can be seen.
   The site used to set the whole Latin column in italics, hiding Scripture; fixed 2026-12-30, local until the next deploy.
   Wilson, 2026-12-30: the site has little traffic and need not be kept as it is.
3. **The *Logic* joins Wolleb and Ames** as a named source in the loci panels. Ruled by Wilson, 2026-12-29.

### 6.5 Marking the voices (RULED by Wilson, 2026-12-31)

- Mark **phrases only**, never a single word. Each mark opens a numbered note under the paragraph, and the note gives the source's **whole sentence**, Latin and English, with the shared words marked.
- **Do not set arguments out in steps.** The purpose is to show the voices, not to lay out each argument.
- A **preface** explains that Latin word order is free, so what we trace is the dogmaticians' particular language, not exact phrases. Draft: `samples/preface-voices.md`.
- **New translation of the whole work for print: RULED yes by Wilson, 2026-12-31.** This settles the open question in item 4. Sumner stays on the site. Latin to translate, measured the same day: 151,600 words in 72 files (65,500 of them Scripture). **Draft complete the same day**, on Opus: `print/en/`, about 221,000 words, 909 notes, 427 source quotations; each chapter read a second time against the Latin. Rules: `print/TRANSLATION-RULES.md`. Open points: `print/QUERIES.md`. Reading copies: `python3 print/build.py`.
- Samples: `samples/i-22-voices.html`, `samples/ii-17-voices.html`, both built by `samples/build.py`.

---

# Part B. Hale, *Milton's Scriptural Theology* (Arc Humanities, 2019)

Added 2026-12-29 after reading the whole book. "H" is a page of it. Hale transcribed the manuscript
three times and co-edited Oxford VIII, so his reports of what the manuscript looks like carry weight.
His literary judgements are his own, and he says so. The copyright page (H iv) allows brief excerpts
in scholarly and educational works with acknowledgement. The house rule (cite, do not quote) still
stands unless Wilson changes it.

## B1. What this changes in Part A

1. **Milton's name in the manuscript.** The 2007 book thought the name might have been added later,
   even in the 1800s. Hale now says it is **Skinner's own hand in capitals** (H 1). §3.1 above and the
   site's About page both follow the older view. Report both, and let neither carry the argument. The
   facsimile plate still shows no name.
2. ***Conjugium* and *matrimonium* (§2e).** The pattern is real, but Hale says Cullington (*Milton
   Quarterly* 44, 2010) has shown that the words differ in meaning and Milton uses them exactly (H 1).
   The note must say so, and must not hint at a second author. Read Cullington first.
3. **The Epistle is probably older than the great chapters.** It promises pages crowded with Scripture
   and little of Milton's own. That fits Book II and I.ix, not I.iv, I.v or I.x (H 12, 14, 27). Say this
   in the Epistle's headnote.
4. **The layers run backwards.** Hale thinks the oldest writing is in the later chapters and that I.v is
   arguably the last finished (H xi). Add this to the chapter-head line proposed in §3.3.

## B2. Collation: good news for the 1825

I compared about 55 of his Latin quotations with our text. **Nearly all agree word for word**, and I
found no new silent change of substance. Where they differ, the 1825 is usually the better witness:

- II.vii ¶5, La 447–8, quoting Ames: Hale prints *non est … Charitatis* (H 95); the 1825 has
  *catholicæ veritatis*. **The 1825 is right.** Ames's own English reads "not universally true".
- I.x-b ¶10: Hale's *debita volentia* (H 73) against *debita benevolentia*. His slip.
- I.v-d ¶3: he drops *humano* but translates it (H 109). His slip.

So quote readings from Oxford VIII, not from either of these books. I.xxvi remains the star example:
he confirms *potissimum* became *Duntaxat*, in the hand of an earlier scribe, not Skinner (H 33–4).

## B3. New notes: the manuscript at work

| Home | Note | H |
|---|---|---|
| I.xvii ¶4, La 234 | Milton first divided renewal into *external* and *internal*, as Wolleb does. He then crossed out a whole paragraph and wrote *natural* and *supernatural*. The 1825 prints only the result, with no note. **With I.xxvi, the best view of him changing his mind.** | 46–7 |
| II.xiv ¶15, La 507 | Nearly all of this on usury is Wolleb's. The sentence saying a loan profits the borrower more than the lender is **Milton's own, added later**. His father lent money. | 41–2 |
| II.ii ¶17, La 399 | The maxim on choosing among evils is Wolleb's. Milton revised its wording twice, and drops the half on punishment to attack the lawyers on usury, divorce and polygamy. | 43–5 |
| II.vii ¶5, La 447 | "*our* Ames": *noster* was added above the line. The chapter goes on to disagree with him. | 95–7 |
| II.vii ¶22, La 454 | *Gomarum* breaks an alphabetical list because it was added late. **Our facsimile shows the insertion** (§2a). The list was probably copied from another book. | 50, 61 |
| I.xxii ¶13, La 271 | "our religion", "our theologians": both words for *our* are later additions, made as he parts from them on faith alone. | 94–5 |
| I.xxxiii-a ¶5, La 373 | The recommendation of Zanchius was squeezed in after the paragraph was finished. | 59 |

## B4. New notes: sources and people

- **"Junius" is often Tremellius.** Milton blames Junius by name for readings of the Old Testament that
  were largely Tremellius's work (H 54–6). This touches I.v-h ¶3, I.x-b ¶¶5 and 7, I.x-c ¶4, I.xxxiii-b ¶8
  and II.xiii ¶13. One general note, then cross-references. It matters here because our whole
  versification apparatus rests on that Bible.
- **The Mass, I.xxviii-b ¶12, La 329.** Wolleb says the priest makes Christ's body with *five* words. Milton
  says *four*. Hale offers several guesses (H 40–1). **Our text answers it:** Milton spells out his four,
  *hoc est corpus meum*, and Wolleb's five are "*For* this is my body". Milton has dropped the liturgy's
  *enim*. Both verified. Our addition, not Hale's.
- **I.xxviii-b ¶14.** Wolleb calls confirmation the Pope's "excrement" (verified). Milton leaves the insult
  out and keeps the laying on of hands as a pious symbol (H 42–3).
- **I.xxvii-b ¶¶1 and 13.** Zanchius is corrected, then praised five pages on (La 304, 309) for saying what Milton
  thought he alone had said. Jeffrey Miller's article on this (*MQ* 47, 2013) should be read first.
- **Selden, I.x-c ¶7.** Milton claims him as an ally on divorce. Hale, following Toomer, says Selden was far
  more guarded (H 32). Attribute this to them.
- **Solomon, I.x-c ¶4.** The verse Milton gives to Solomon, Prov. xxx. 21–23, belongs in the Bible to
  Agur (H 93). Sumner does not remark on it.
- **Virgil, I.x-c ¶2.** *Non gryphes equis*, "not griffins to horses", is *Eclogue* viii. 27 (H 82). Sumner
  missed it, and no English note of ours has it.
- **Penelope, II.ix ¶10; Ovid, I.xi ¶20.** Pagan witnesses in a book drawn "only" from Scripture. Hale's
  ch. 7 is a full survey. Use it for one general note, not many small ones.
- **England, II.xvii ¶29, La 535.** "Bishops once, and now most magistrates": written after bishops were
  abolished and before they returned (H 1, 47). A dating clue in the text itself.

## B5. For the headnotes

- **I.v.** Matt. xxviii. 19 is the text most often used for the Trinity. Milton never faces it in I.v. He
  puts it off to I.vi-b ¶8 and there explains it as what the believer receives (H 104). The I.v
  headnotes should tell the reader where it went.
- **I.v-g ¶7.** *Palmarius*, "prize passage", stands in very large script in the manuscript, evidently for
  sarcasm (H 112).
- **I.x.** The title admits marriage was tacked on (*ubi etiam*). Hale traces how the chapter slid from Eden
  to the Sabbath to divorce (H 31–3).
- **I.ii ¶27.** Hale independently feels the difficulty Sumner felt: "most blessed" does not fit texts about
  mercy (H 25). Cite both.
- **I.iv.** Milton is close to ordinary Arminian teaching here, not wild (H 35). Compare p. 117 of the 2007
  book, which finds his view of reprobation unusual. Give both.

**One caution.** Hale thinks Milton "manhandles" Scripture, and that he knew his answers before he looked.
That is a critic's view and belongs in the introduction with his name on it, not in the notes.

## B6. For the print plan

1. **The introduction gains a fifth part: how to read it.** Hale's best service is to the Epistle, which he
   reads paragraph by paragraph (ch. 1). It strengthens the case for transcribing it first.
2. **Print the Epistle and the *Præfatio* to I.v so that they can be compared.** They are Milton's two
   direct addresses to the reader, and both fall in volume 1.
3. **Loci pass:** compare Wolleb phrase by phrase, not only topic by topic. The interest is at the exact
   word where Milton leaves him.
4. **Bible edition to check.** Hale works from the 1623–24 Junius–Tremellius–Beza. Our versification
   tables rest on Hanau 1603. Before print, spot-check that the two divide the chapters alike.
5. **Milton's own *Logic* also has two books and fifty chapters, split 33 and 17** (H 2, 22), exactly like
   this treatise. A striking fact for the introduction, once checked in the 1672 text.

**To find:** Oxford VIII; Cullington 2010; Miller 2013; Kerr and Hale on I.xvii–xviii (*Milton Studies* 54,
2013); Hale and Cullington on the Epistle (*Milton Studies* 53, 2012).

**Hale's own slips, not to be copied:** he places the *analusai* passage in I.xiv (H 71); it is I.xiii ¶12.
