# Round 2, tagging / NER / OCR branch: every system considered, and why it is in or out

Rules followed: `/home/user/scorewitness/tests/library2_plan.md`, published before any system in this
round was installed or run. Every exam started is reported below, whatever the result. Pass mark is
the claimed figure minus 0.05 on the proportion scale, the same convention as round 1
(`published_exam_plan.txt`: "Test Accuracy 95.0% ... Accepted drop 0.05, so pass mark 0.90").
Results: `(working copy) tag.jsonl`

Network note: huggingface.co is blocked from this container, and so are
nlp.stanford.edu, zenodo.org, lindat.mff.cuni.cz, ufal.mff.cuni.cz, paddleocr.bj.bcebos.com,
doctr-static.mindee.com, www.jaided.ai, arxiv.org and aclanthology.org. Reachable: PyPI, npm,
github.com, raw.githubusercontent.com, objects.githubusercontent.com, storage.googleapis.com,
*.amazonaws.com, kaggle.com. That is why several well-known systems below are "not testable":
their weights or their claim now live only behind a blocked host.

## IN - exams run (8 systems, 8 makers)

| # | System | Maker | Task | Why it qualified |
|---|--------|-------|------|------------------|
| 1 | tesseract 5.3.4 | Tesseract OCR project (Google / tesseract-ocr) | OCR | Numeric char-error claim in the project's own DAS2016 tutorial, held in the tesseract-ocr/docs repo; engine installs from Ubuntu archive; independent human-keyed UNLV/ISRI page images reachable on the Google Code archive |
| 2 | pyvi 0.1.1 | Tran Viet Trung | POS tagging (Vietnamese) | "Vietnamese pos tagging f1_score = 0.925" in README.rst; CRF model bundled in the wheel |
| 3 | en_core_web_md 3.8.0 + spaCy 3.8.21 | Explosion AI | POS tagging (English, PTB tags) | tag_acc published in the model's own meta.json. NOT a small model - the brief bars re-testing the ten spaCy *small* models already in the library |
| 4 | lemminflect 0.2.4 | Brad Jascob | Lemmatisation (English) | Published accuracy table in README (95.6% overall on AGID); tables bundled in the wheel |
| 5 | kiwipiepy 0.26.0 | Minchul Lee / bab2min | Morpheme segmentation + tagging (Korean) | README states about 94% on written text, 87% on web text; model ships as kiwipiepy_model on PyPI |
| 6 | pysbd 0.3.4 | Nipun Sadvilkar | Sentence boundary detection (English) | "PySBD passes 97.92% of the Golden Rule Set examplars for English" in README; pure-python rules, no download |
| 7 | hazm 0.7.0 + v0.5 resources | Roshan Research | POS tagging (Persian) | README accuracy table "POSTagger 98.8%". Only reachable Hazm POS model is the one in the v0.5 resources bundle on GitHub releases (current weights are HF-only). Version mismatch is recorded in the exam's own notes |
| 8 | deepcut 0.7.0.0 | Rakpong Kittinaradorn and contributors | Word segmentation (Thai) | README performance table: Precision 97.8%, Recall 98.5%, F1 98.1% on held-out NECTEC BEST; weights bundled |

## OUT - no numeric accuracy claim published by the makers
Criterion 2 of the plan fails. Searched the README, the docs in the project's own repository, and the
shipped source. Recorded, not quietly dropped.

- **NLTK averaged perceptron tagger** (NLTK Project). Checked `nltk/tag/perceptron.py`,
  `nltk/tag/__init__.py` and the project README. The only figures NLTK publishes are
  "Finds 0.94 accuracy on 'sv' (Swedish) test set" in the docstring of `_train_and_test`, a function
  that retrains the tagger, and a `UnigramTagger` doctest result of 0.735 on Brown. Neither is a
  claim about the shipped English tagger, so there is nothing to put a pass mark against.
- **EasyOCR** (Jaided AI). No accuracy figure anywhere in the README or the repository; the model
  pages that might carry one are on www.jaided.ai, which is blocked.
- **Calamari / calamari_models** (Calamari-OCR). The model README describes each model's training
  corpus but publishes no CER or accuracy figure; the paper that does is on a blocked host.
- **nagisa** (Taishi Ikeda). README and readthedocs source carry no accuracy figure.
- **PyThaiNLP** POS tagger. No accuracy figure in the README or `docs/api/tag.rst`.
- **khmer-nltk**, **underthesea**, **RapidOCR**, **keras-ocr**: no numeric accuracy figure found in
  the README or reachable docs.
- **RDRPOSTagger** (Dat Quoc Nguyen). The README points to accuracy figures "in our *AI
  Communications* article" rather than stating any; aclanthology.org and arxiv.org are blocked, so
  no citable number could be obtained.

## OUT - not testable in this container
Criterion 1 of the plan fails.

- **Stanza** (Stanford NLP). Models are fetched from huggingface.co (blocked); nlp.stanford.edu,
  the old mirror, is blocked too.
- **flair** (Flair / Humboldt). All weights on huggingface.co (blocked).
- **PaddleOCR** (Baidu). Weights on paddleocr.bj.bcebos.com (blocked).
- **docTR** (Mindee). Current weights on huggingface.co and doctr-static.mindee.com (both blocked).
  Only the v0.1.0 assets remain on GitHub releases, and those do not match the published results table.
- **Kraken** (Benjamin Kiessling). Default model is fetched from zenodo.org (blocked).
- **UDPipe** (Charles University). Models on lindat.mff.cuni.cz / ufal.mff.cuni.cz (both blocked).
  This one hurt: UDPipe publishes per-treebank accuracy for every model.
- **pkuseg** (lancopku, Peking University). Claim is fine (F-score 96.88 MSRA, 94.21 WEIBO, 91.29 all
  average, in the README), but the package will not build on Python 3.13:
  `Failed to build 'pkuseg' when getting requirements to build wheel`. A maintained fork
  (spacy-pkuseg) has wheels, but running the model through a fork is not "the system unmodified".
- **pattern** (CLiPS, University of Antwerp). Claim is good and specific - the official
  documentation says "The overall accuracy is about 95% (95.8% on WSJ portions 22-24)". Installed
  from PyPI and then from the official git repository; both raise
  `RuntimeError: generator raised StopIteration` when the lexicon loads, because the shipped loader
  relies on pre-PEP-479 generator behaviour and this container has Python 3.13. Patching it would
  mean editing the system, which rule "the system is run unmodified" forbids.
- **CKIPtagger**, **LAC**, **HanLP**, **LTP**, **trankit**, **camel-tools**, **farasa**: weights on
  Google Drive, bcebos, HF or vendor hosts, all blocked.

## Ground truth used
- Universal Dependencies treebanks (CC BY-SA 4.0), test splits only, from
  raw.githubusercontent.com/UniversalDependencies: English-EWT, Vietnamese-VTB, Korean-GSD,
  Persian-Seraji, Thai-PUD. Labels are made by people. None is listed as a training source by the
  systems tested against it; the one real doubt (pyvi and the Vietnamese Treebank) is written into
  that exam's notes.
- UNLV/ISRI Fourth Annual Test of OCR Accuracy, set bus.3B: 200 scanned 300-dpi pages with
  human-keyed transcriptions, Apache 2.0, from the Google Code archive of
  isri-ocr-evaluation-tools.

## How the ranges are computed
Exact Clopper-Pearson 95% interval. Words in a sentence, characters on a page and boundaries in a
document are not independent, so each exam is treated as grouped: a cluster-robust (ratio estimator)
variance gives an effective sample size, and the exact interval is computed at that size. `n` is the
real number of cases, `n_eff` the shrunken size the interval uses. This is stricter than round 1,
which computed the interval on the raw count, so round-2 ranges are wider.

## Summary of the exams actually run

9 exams, 8 systems, 8 makers. Round 1 was 12 exams on 3 systems, 10 of them one model family, so this
branch alone roughly triples the maker count of the library.

| Exam | Maker | Task | Claim | Pass mark | Measured | 95% range | Verdict |
|---|---|---|---|---|---|---|---|
| Tesseract OCR, English business letters | Tesseract OCR project (Google) | OCR | 0.9824 | 0.9324 | 0.9580 | 0.9424-0.9705 | supported |
| Hazm Persian word classes | Roshan Research | POS | 0.9880 | 0.9380 | 0.9556 | 0.9520-0.9590 | supported |
| LemmInflect English lemmas | Brad Jascob | lemmatisation | 0.9560 | 0.9060 | 0.9631 | 0.9591-0.9668 | supported |
| spaCy medium English word classes | Explosion AI | POS (PTB) | 0.9731 | 0.9231 | 0.9274 | 0.9226-0.9320 | cannot tell |
| pyvi Vietnamese word classes | Tran Viet Trung | POS | 0.9250 | 0.8750 | 0.8649 | 0.8585-0.8712 | not supported |
| deepcut Thai word segmentation | Rakpong Kittinaradorn | segmentation | 0.9810 | 0.9310 | 0.8624 | 0.8565-0.8683 | not supported |
| Kiwi Korean morpheme analysis | Minchul Lee / bab2min | morph + POS | 0.9400 | 0.8900 | 0.8305 | 0.8241-0.8369 | not supported |
| pySBD English sentence boundaries | Nipun Sadvilkar | sentence boundaries | 0.9792 | 0.9292 | 0.6553 | 0.5998-0.7060 | not supported |
| spaCy medium English named entities (recall) | Explosion AI | NER | 0.8507 | 0.8007 | 0.1785 | 0.1648-0.1924 | not supported |

Supported 3, not supported 5, cannot tell 1.
Median gap between claimed and measured: 0.0601 (6.0 points).
Gaps, smallest to largest: -0.0071, 0.0244, 0.0324, 0.0457, 0.0601, 0.1095, 0.1186, 0.3239, 0.6722.
One system beat its own claim (LemmInflect, by 0.7 points).

Read with the plan's own limits in mind: this is a convenience sample of open-source projects that
publish a checkable number, every claim here was made for a dataset other than the one we tested on,
and differing labelling conventions are a real and honest reason a claim can fail on new data. The
two largest gaps (spaCy NER on Twitter, pySBD on web text) are both cases where the convention and
the domain differ sharply from what the claim was measured on, and both exams say so in their notes.
No system was modified, and no gold data was altered after a score was seen.
