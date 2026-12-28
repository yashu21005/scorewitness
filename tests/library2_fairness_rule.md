# Which exams are a FAIR test of the maker's claim
Rule fixed here before the headline number is computed. An exam is COMPARABLE only if all three hold:
A. **Same version.** The weights or code we ran are the ones the published claim describes.
B. **Same task definition.** The label scheme and the measure mean the same thing in the claim and in our test data.
C. **General claim.** The claim is about the system's ability in general, not about passing a specific curated set of exemplars.
An exam failing any of these is still published, with the reason, but it is NOT used for the headline. A claim we cannot check fairly is a finding in itself, not a failure to report.

| Exam | A version | B definition | C general | Comparable? | Reason |
|---|---|---|---|---|---|
| Tesseract 5.3.4 OCR | yes | yes | yes | **YES** | Claim is char accuracy; we measure char accuracy on different scanned pages |
| spaCy medium, word classes | yes | yes | yes | **YES** | Claim is tag_acc in the shipped model file; same measure, different corpus |
| LemmInflect 0.2.4 lemmas | yes | yes | yes | **YES** | Scope matches the published table exactly |
| pyvi 0.1.1 Vietnamese tags | yes | yes | yes | **YES** | Micro F1 with one tag per token equals accuracy |
| Kiwi Korean morphemes | yes | borderline | yes | **YES, flagged** | Korean morpheme boundaries differ a little between Kiwi and the treebank |
| Hazm Persian tags | **NO** | yes | yes | **NO** | The README figure is for the current tagger, whose weights are only on a blocked host; we could run only the older v0.5 weights |
| deepcut Thai segmentation | yes | **NO** | yes | **NO** | Thai word boundaries follow different conventions in BEST and in the treebank; the two are not the same question |
| pySBD sentence boundaries | yes | **NO** | **NO** | **NO** | The claim is "passes 97.92% of the Golden Rule Set exemplars", a specific curated list, not general text |
| spaCy medium, named entities | yes | **NO** | yes | **NO** | 35.8% of the gold entities in that corpus are a bare @ or hashtag token, which no model trained on news can match |

**Comparable exams: 5 of 9.** This classification was written from the exam descriptions, and it removes two of the three worst-looking failures, which weakens our headline rather than helping it.
