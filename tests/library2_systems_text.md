# Round 2, text families: every system considered
Rules followed: /home/user/scorewitness/tests/library2_plan.md (published before any system was installed or run).
Families in scope for this worker: language identification, toxicity/profanity, sentiment, spam, spelling/grammar.
Results: (working copy) text.jsonl (11 exams, 10 systems, 10 makers).
Pass mark = claim - 0.05. Interval = exact Clopper-Pearson 95%. Nothing was scored before the system was accepted.

## IN - examined (10 systems, 11 exams)
| system | maker | why in |
|---|---|---|
| lingua-language-detector 2.2.0 | Peter M. Stahl | installs from PyPI; per-language sentence accuracy published in accuracy-reports/; 2 exams (German 99.70%, English 99.30%) |
| eld 1.0.6 (Nito-ELD) | nitotm | installs from PyPI; benchmark table in README (Sentences 98.8%) |
| fast-langdetect 1.2.0 (fastText lid.176) | LlmKira (sudoskys) | installs from PyPI; model fetched from the makers' own GitHub release mirror; README claims "up to 95% accuracy" |
| alt-profanity-check 1.9.1 | Dimitris Mistriotis | installs from PyPI; README accuracy table (95.0%) |
| vaderSentiment 3.3.2 | C.J. Hutto & Eric Gilbert | installs from PyPI; F1 Classification Accuracy = 0.96 in the ICWSM-14 paper shipped in the repo |
| wink-sentiment 5.0.2 | GRAYPE Systems / winkjs | installs from npm; README claims 77% |
| Pattern 3.6 | CLiPS, University of Antwerp | PyPI no longer serves 3.6, installed from the project git repo (allowed by the plan); docs claim "about 75% for movie reviews" |
| spam-detector-ai 2.3.1 | Adams Pierre David | installs from PyPI with pre-trained models; README publishes per-model accuracies (SVM 0.9748) |
| textblob 0.20.1 | Steven Loria | installs from PyPI; docs claim spelling correction "about 70% accurate" |
| jamspell 0.0.12 | Filipp Ozinov | PyPI wheel will not build under pip isolation; built from the project git repo with swig 4.2 (unmodified source), English model from the makers' model repo; README claims 79.53% fix rate |

## OUT - not testable (installable, or claim, or both, unavailable here)
| system | reason |
|---|---|
| profanity-check 1.0.3 (Victor Zhou) | installs, but imports `sklearn.externals.joblib`, removed in scikit-learn 0.23; the pinned old scikit-learn has no wheel for Python 3.13 and does not build. Its 95.0% claim is the same table alt-profanity-check republishes, so the fork was examined instead. |
| pycld3 / gcld3 (Google CLD3) | C++ extension fails to build in this container |
| fasttext-langdetect / zafercavdar | model served only from dl.fbaipublicfiles.com, blocked here |
| Detoxify, german-sentiment-lib, pysentimiento, flair, contextualSpellCheck, gramformer | weights served only from huggingface.co, blocked here |
| dostoevsky | publishes "~0.71 F1 score" (not an accuracy share) and downloads weights from a non-allowed host |
| language-tool-python / LanguageTool | the LanguageTool archive is served from languagetool.org, blocked here; also no published accuracy share |
| neuspell | publishes 96.58% accuracy / 79.76% word correction rate, but needs torch plus separately hosted checkpoints; left out to stay inside the download budget |
| profanity-filter (rominf) | no release on PyPI ("no matching distribution") |

## OUT - installs fine, but the makers publish no numeric accuracy claim we can cite
langdetect 1.0.9 (Michal Danilak / port of Nakatani Shuyo) - README and PyPI page give no number; the upstream
99% figure lives only on Google Code / SlideShare pages that are not reachable here.
Also: langid 1.1.6 and py3langid 0.4.0 (accuracy is in the ACL paper, not in the README, and aclanthology.org is
not reachable), pycld2 0.42 / CLD2, franc 6.2.0, languagedetect 2.0.0, cld 2.10.1, better-profanity 0.7.0,
bad-words 4.1.5, leo-profanity, obscenity, @tensorflow-models/toxicity, HateSonar 0.1.0, pyspellchecker 0.9.1,
autocorrect 2.6.1, symspellpy 6.10.2 / SymSpell, sentiment 5.0.2 (npm), nspell, retext-spell, spam-filter (npm),
spam-detection (npm), spampy, spam-classifier, afinn, asent, polyglot, textcat, guess_language-spirit.
simplemma 2.0.0 does publish 0.91-0.97 accuracy, but for lemmatisation, which is outside these five families.

## Test data used, and the training-source checks
- Universal Dependencies 2.x test splits, 40 treebanks (github.com/UniversalDependencies). Licence per treebank,
  CC BY-SA 4.0 or CC BY-NC-SA 3.0/4.0; recorded in data/ud/licences.json. Human-annotated. Sentences in one
  treebank are grouped (same corpus, and in some treebanks the same documents); a cluster bootstrap over
  documents/languages is reported alongside the Clopper-Pearson interval and agreed with it in every case.
  fastText lid.176 lists Wikipedia among its training sources and some UD treebanks are built from Wikipedia text,
  so overlap cannot be ruled out there; Lingua and ELD train on Wortschatz/other corpora, not on UD.
- TweetEval sentiment and offensive test splits (github.com/cardiffnlp/tweeteval). "TweetEval is released without
  any restrictions but restrictions may apply to individual tasks ... or Twitter". Human-labelled (SemEval-2017
  Task 4; OffensEval 2019/OLID). alt-profanity-check names the t-davidson corpus and the Kaggle Jigsaw data as its
  training sources, so both were ruled out and OLID used instead. VADER's own 4,200-tweet rated set was checked
  against the TweetEval sentiment test split: 0 of 12,284 tweets overlap.
- SMS Spam Collection v.1, copy at github.com/justmarkham/pycon-2016-tutorial. Free for research with citation.
  spam-detector-ai's own training file (data/spam.csv, 319,735 rows) is e-mail text and contains none of these
  SMS messages.
- Wikipedia "Lists of common misspellings/For machines" as shipped in npm `misspellings` 1.1.0 (module GPL-3.0,
  word list CC BY-SA 3.0); 4,081 single-token lowercase pairs after the filter fixed before scoring.

## Things a reader should weigh
- Reported for completeness: the Nito-ELD exam was first run over 40 languages including Indonesian. Indonesian is
  not one of ELD's 60 supported languages (it answers Malay), so it was dropped as out of scope before any verdict
  was taken; with Indonesian the score was 0.9531 on 15,466 cases, without it 0.9784 on 15,066.
- Lingua English scored 0.8242 over all UD English-EWT sentences (mean length 59 chars, much web and e-mail
  fragment text) but 0.9814 on the 539 sentences of 50 characters or more. The claim is for 1,000 sentences
  averaging 108 characters. Short input is the whole of the difference.
- wink-sentiment and Pattern return a score of exactly 0 on 1,478 and 2,179 of the 6,347 tweets; those are counted
  as not correct, because a binary verdict was asked of them. Ignoring those cases the shares would be 0.803
  (wink-sentiment) and 0.699 (Pattern).
- spam-detector-ai's 0.3235 is a domain result, not a bug: it is trained on e-mail and flags most short SMS text
  as spam. Its published 0.9748 is for its own held-out e-mail split.
- JamSpell's published 79.53% fix rate was measured on words inside whole sentences with machine-generated typos;
  it was given one real misspelling at a time here, with no context for its language model, and still cleared the mark.
- All claims except VADER's and spam-detector-ai's are accuracy shares. VADER's published figure is an F1; the
  measured figure is the share labelled correctly, which equals micro-F1 for single-label three-class data.
