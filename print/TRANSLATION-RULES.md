# Rules for the new translation (print edition)

Approved by Wilson, 2026-12-31. The models are `print/en/1-22.md` and `print/en/2-17.md` ¶¶13–16. Change a rule only here, with a date.

## 1. What we are making

A new English of the 1825 Latin (`## la` in `chunks/`), plain and modern, close enough to Milton's words that a reader can hear whose language he is using.
**Work from the Latin.** Draft the whole paragraph before looking at Sumner (`## en-sumner`), then use him only to check the sense. Never borrow his sentences.

- Short, plain words where the Latin allows. No "whereby", "herein", "thereof". No contractions.
- Keep Milton's order of thought and his joints: *itaque, igitur* "therefore, so, then"; *enim, nam* "for"; *autem* "but, now"; *quidem*; *nempe, nimirum* "that is, namely"; *porro* "further"; *at* "but"; *sane, certe* "surely, certainly". They carry the argument. Long sentences may be cut, but nothing is dropped and nothing is added.
- **Keep the voices apart.** *inquis, inquiunt* "you say", "they say"; *respondeo* "I answer"; *nonnulli* "some people"; *alii* "others"; *nostri* "our own people"; *vulgo* "commonly"; *ut aiunt, quod vocant* "as they say", "what they call". Keep his sarcasm, his first person, his questions as questions. Never turn them into "it is objected".
- Do not soften him where he is unorthodox, and do not sharpen him.
- **Never write a word that is not in the Latin** to explain it. Explanation goes in a note.

## 2. Form

One file per chunk, `print/en/<slug>.md` (slug = chunk name without `ddc-`). First line is a comment; then one line per Latin paragraph: `¶4 text…`. Same numbers as the Latin, all of them, one line each. Verse keeps ` / `.

- **Small capitals** (`**…**` in the Latin): write in CAPITALS, no asterisks.
- **Scripture** is in *italics*, exactly where the Latin has it, and **is translated from Milton's Latin**, never copied from an English Bible. Same Latin, same English, when it comes round again. Roman words inside a quotation are Milton's own: keep them outside the italics, as printed.
- Truncation dashes as printed: `*…whom he called—.*`
- References in modern form: `Rom. 3:24`, `1 Cor. 6:9, 10, 11`, `and 5:16`, `and v. 19`, `&c.` Keep **every** reference, in order, with the number the Latin prints. English book names: Gen. Exod. Lev. Num. Deut. Josh. Judg. Ruth 1 Sam. 2 Sam. 1 Kings 2 Kings 1 Chron. 2 Chron. Ezra Neh. Esth. Job Ps. Prov. Eccles. Song Isa. Jer. Lam. Ezek. Dan. Hos. Joel Amos Obad. Jonah Mic. Nah. Hab. Zeph. Hag. Zech. Mal. Matt. Mark Luke John Acts Rom. 1 Cor. 2 Cor. Gal. Eph. Phil. Col. 1 Thess. 2 Thess. 1 Tim. 2 Tim. Tit. Philem. Heb. James 1 Pet. 2 Pet. 1 John 2 John 3 John Jude Rev. Apocrypha: Wisd. Ecclus. Bar. 1 Macc. 2 Macc. Tob.
  Psalm and other verse numbers follow Milton's Bible (Junius–Tremellius) and may differ by one from ours; leave them.
  *Et v. 7* after another chapter can mean chapter 5, verse 7: test it against the words quoted.
  **Chapter divisions differ too**, by up to six verses. Before calling a reference wrong, look at the page: `print/BIBLE-CHECKS.md` (2026-12-31) found that most odd numbers are his Bible's own.
  **A misprinted reference** is corrected only if the chunk's `## Notes` or `loci/` file has already established it, and always with a note: `The 1825 Latin prints "xiii. 3".`
- **Latin that seems wrong**, with no established correction: translate what is printed, and say so in a note.
- Greek and Hebrew stay in their script. If Milton does not explain the word, add its sense in square brackets.
- Straight quotation marks. Titles of books in italics.

## 3. Words fixed in advance

| Latin | English | |
|---|---|---|
| justitia | righteousness / justice | By context; never one word throughout. **Note it at first use in the chapter**, and where it leans the other way |
| justus, justificare | just, justify | always |
| essentia · substantia · subsistentia · hypostasis · persona · natura | essence · substance · subsistence · hypostasis · person · nature | One for one. Milton's case turns on them |
| unus numero | one in number | |
| gignere, genitus · generatio | beget, begotten · generation | |
| proprius | own, his own; "in the proper sense" of words | |
| virtus | virtue; "power" when it is God's | |
| numen | the divine power | |
| deitas · divinitas | deity · divinity | "Godhead" is not used |
| ens | being | |
| a quo · ex quo · per quem | from whom · out of whom · through whom | |
| verbum · sermo (John 1) | Word · Speech when Milton sets them side by side; *Sermo* alone is "Word", with the note in I.v b | |
| efficientia (interna, externa) | efficiency (internal, external) | |
| causa efficiens, materialis, formalis, finalis, instrumentalis | efficient, material, formal, final, instrumental cause | terms of the schools, kept |
| decretum · prædestinatio · electio · reprobatio | decree · predestination · election · reprobation | |
| fœdus · testamentum | covenant (between states, treaty) · testament | |
| resipiscentia · pœnitentia | repentance · penitence | He distinguishes them |
| fides salvifica | saving faith | |
| charitas · dilectio, amor | charity · love | |
| pietas, pius · impius | godliness, godly · ungodly | |
| cultus | worship | |
| satisfactio · meritum | satisfaction · merit | |
| exinanitio · exaltatio | emptying · exaltation | |
| insitus, insitio | planted in, planting | |
| auctio | growth | |
| internus, externus | inward, outward (of man, worship, the call); internal, external (of God's acts, and of causes) | |
| anima · animus · mens · spiritus | soul · mind, heart, courage · mind · spirit | The soul chapters turn on it: *anima* is always "soul" |
| homo | man; *homines* "men" or "people" as is natural | |
| ecclesia · presbyter · episcopus · minister · populus · plebs | church · presbyter · bishop · minister · people · common people | |
| pontificii, papistæ | papists | |
| theologi | theologians | |
| Servator · Mediator | Saviour · Mediator | |
| Jehova | Jehovah | |
| libertas Christiana | Christian liberty | |
| conjugium, matrimonium · connubium · divortium | marriage · wedlock · divorce | |
| res mediæ, indifferentes | things indifferent | |
| vulgo, communis sententia | commonly, the common opinion | |
| locus | passage, place (of Scripture); head (of doctrine) | |
| præstitutum · propositum | fixed plan · purpose | added from I.iv |
| prænotio · præscientia | foreknowledge · prescience | |
| defectio · injustitia · contumacia · improbus | falling away · unrighteousness or injustice (as *justitia*) · stubbornness · wicked | |
| voluntas signi · beneplaciti | will of the sign · of good pleasure | |
| concupiscentia · cupiditas · reatus | concupiscence · desire · guilt | added from I.xi–xiii |
| privatio · compositum · animalis | privation · compound · natural (*homo animalis*, *vita animalis*); but *corpus animale*, 1 Cor. 15:44, "animal body"): the word comes from *anima*, soul; note it | |
| adventus (Christi) · sepulchrum | coming · grave | |
| a (quo) · ex · per | from · out of · through | I.vii turns on it. *Esse ex Deo* of the Spirit: "from God" |
| virtus · potentia (paired) · potentia materiæ | power · might · potency of matter | |
| arrhabo · pignus · missio | deposit · pledge · sending | |
| trias | Trinity, noted | |
| arbitrium · libere agentes | choice · free agents | added from I.i–iii |
| per accidens · per se | by accident · in itself | |
| a sæculo · in sæculum · ævum | from of old · for ever · aeon | |
| benignitas · vis | kindness · force | |
| malum culpæ · malum pœnæ · malitia | evil of fault · evil of punishment · wickedness | added from I.viii–x |
| tentatio | temptation (also of trial by God) | |
| dimittere · repudiare · torus · individua · solatium | send away · put away · bed · undivided · comfort | marriage |
| æquitas | equity (of law); fairness (in dealings) | |
| cœtus · sigillum · custos · fidelis | assembly · seal · guardian · one of the faithful, believer | added from I.xxix–xxx |
| cleris (1 Pet. 5:3) | the clergy, noted | |
| certitudo salutis · inchoatus · manere | certainty of salvation · begun · remain | added from I.xxiii–xxvi |
| deficere · excidere · recedere | fall away (of faith, fail) · fall away wholly · draw back | |
| obsignare · exhibitio · institutio · pravitas | seal · exhibition · instruction · crookedness | |
| communio · communicatio | communion · sharing | |
| beneplacitum · benevola voluntas · benevolentia | good pleasure · kind will · goodwill | |
| ditio · securitas (sign of the end) · exlex | jurisdiction · unconcern · lawless one | added from I.xxxi–xxxiii |
| illustris adventus · pœna damni, sensus | bright coming · punishment of loss, of sense | |
| munus · communicatio idiomatum · θεάνθρωπος | function · communication of idioms · Greek kept, [God-man] once | added from I.xiv–xvi |
| causæ proximæ · integer · tolerantia · carnalis | proximate causes · whole · endurance · fleshly | added from II.i–iii |
| scandalum · offendiculum · æmulatio | offence · stumbling block · emulation | |
| pactum · pædagogus · dispensator · exhibitus | covenant · tutor · dispenser · set forth | added from I.xxvii–xxviii |
| coalitio · stipulatio · sponsio | growing together · engagement · pledge | |
| usura · fœnus · servus | usury · interest · servant, noted | added from II.xiv–xvii |
| renovatio · vocatio · agnitio · fiducia · persuasio | renewal · calling · acknowledgement · trust · persuasion | added from I.xvii–xxi |
| mortificatio, vivificatio · castigatio · alteratio | putting to death, making alive · chastisement · alteration | |
| defectio in Old Testament quotations | transgression | Milton's Bible uses it for the Hebrew word. In his own prose and the New Testament, "falling away" |
| honestas · existimatio · fortunæ | decency as a virtue (II.ix), honour when it is another's chastity (II.xii) · good name · property | added from II.xi–xiii |
| mansuetudo · placabilitas · ultio · candor · veracitas · taciturnitas | meekness · placability · vengeance · candour · truthfulness · reticence | |
| mendacium · dolus · correptio · increpatio | lie · deceit · correction · rebuke | |
| verecundia · modestia · lautitia · parsimonia · ira, iracundia | a sense of shame · modesty · elegance · thrift · anger, wrath | added from II.vii–x |
| sabbathum | Sabbath, with a capital | |
| jusjurandum · asseveratio · petitio | oath · assertion · petition | added from II.iv–vi |
| maledictum · convitium · probrum · contumelia | reviling · abuse · insult · affront | |
| pytho · hariolus | medium · soothsayer | |

New hard words: choose, keep to the choice through the chapter, and list it at the end of your report.

## 4. Marking the voices (Wilson, 2026-12-31)

Two source books: **W** = Wolleb, *Compendium* (Cambridge 1642); **A** = Ames, *Medulla* (London 1629). **O** = any other party whose view Milton reports.

- `{W3:phrase}` marks Wolleb's language and opens note 3. **Phrases only, never one word.** `{O:some people hold that…}` may stand without a note: mark the words that report the other side's view, not Milton's answer. When the other party is Wolleb or Ames and the words are his, use W or A, not O. An objection that carries its own *inquis*, "you say", needs no mark.
- The evidence is in `loci/ddc-B-CC.md`. Mark only what it marks **TAKES**, **ADAPTS**, **TURNS**, **ANSWERS** or **BREAKS** *with shared words*, where Milton's Latin and the source really use the same language. Word order does not matter; vocabulary does. A shared Bible verse, or a shared idea in other words, is not marked. Shared language that you find yourself on the page may be marked too; say so in your report, so that `loci/` can be brought up to date. Few and sure is better than many. A chapter may have none.
- `print/en/<slug>.la.tsv`: the same marks for the Latin column: `4<tab>W3<tab>exact words from the Latin`. At least two words each, each string occurring once in its paragraph.
- `print/en/<slug>.sources.tsv`: `note<tab>W or A<tab>citation<tab>Latin sentence<tab>English sentence`. The source's **whole sentence** (… for a long tail), shared words in `[[ ]]` in both languages; single words may be marked here. Citation: `Wolleb I.30, canon x, p. 173`; `Ames, Medulla I.27, thesis 6, p. 138`.
  **Take the Latin from the page image** (`tools/loci-page.sh w173`, then Read `raw/loci/pages/…`). The scan text is only a finding aid. Expand contractions, write s for long s, keep the spelling otherwise. English: ours, not Ross's.

## 5. Notes

`print/en/<slug>.notes.tsv`: `1<tab>text`. **Number and anchor `[^1]` go in the same edit**, numbers in order from 1 in each file. Anchor after the punctuation, at the sentence the note is about.

Write a note only for: (a) a marked voice, when there is a source sentence to show; (b) *justitia* and other words English cannot carry; (c) an established misprint or a doubtful reading; (d) an unnamed opponent, person or book the reader must know; (e) a place where the argument cannot be followed without help. One to four short sentences. Usually 4–15 to a file.
**Only facts already in `loci/`, the chunk's notes or `PRINT-NOTES.md`, or that you can see in the text itself.** From memory, nothing. No claim that anything is new or unnoticed. Do not quote modern scholars. Say "Sumner" where the find is his.
Plain words, whole sentences, no jargon of ours (no "TAKES", "P", "chunk", "loci").

## 6. Check before you finish

`python3 print/check.py <slug>` must pass. Then reread your English once against the Latin, paragraph by paragraph, for dropped clauses, wrong subjects, lost negatives and *non solum*.
