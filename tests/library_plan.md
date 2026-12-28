# Public exam library: rules fixed before scoring
Published in this repository before any score below was computed. Every exam listed is reported, whatever the result.

**Which AIs.** Chosen for convenience, not at random. We did not look at any score first.
1. Word-class taggers: spaCy 3.8.0 small models. All ten languages where the official model file states an accuracy and an independent Parallel Universal Dependencies (PUD) test set could be downloaded: German, Spanish, Finnish, French, Italian, Polish, Portuguese, Russian, Swedish (`pos_acc`, universal word classes) and English (`tag_acc`, Penn Treebank tags).
2. Language detector: lingua-language-detector 2.2.0, all supported languages switched on, on every PUD language downloaded (20). The claim is the average of its own published single-sentence accuracy for those 20 languages.

**Test data.** The complete PUD test set for each language: 1,000 news and Wikipedia sentences, marked by people. PUD is not listed as a training source in the spaCy model files. We cannot rule out that lingua's training text overlaps with it.

**Measure.** Share correct. Taggers receive the test set's own word splits, which helps them. Words inside one sentence are not independent, so the sentence is treated as the person or group.

**Pass mark.** Claimed accuracy minus 0.05, as in our first exam. Supported if the whole 95% range is at or above it, not supported if the whole range is below it, otherwise cannot tell.

**Known limits, stated in advance.** Different corpora follow different marking rules, above all for German, Russian and English, whose models were not trained on Universal Dependencies data. A fail can mean "the rules differ here" and does not show that the maker's claim was false. One model family makes up most of the library.
