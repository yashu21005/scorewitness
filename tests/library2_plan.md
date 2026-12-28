# Exam library, round 2: rules fixed before any score is computed
Published in this repository before we installed or ran a single system in this round. Every exam we start under these rules is reported, whatever the result, including systems that pass and systems we fail to test.

## Why round 2 exists
Round 1 was honest but narrow: 12 exams on only 3 systems, and 10 of those 12 were one model family (spaCy small) in different languages. That is not evidence about AI claims in general, and we have corrected the wording on the site to say so. Round 2 widens the library so the question "do published accuracy claims hold on new data?" is answered across many independent makers.

## Which systems we will examine
A system is eligible if ALL of the following are true, judged before any score is computed:
1. It is installable in this container from PyPI, npm or a public git repository, with the model weights it needs. (Several model hosts are blocked from here; a system we cannot install is listed as "not testable" with the reason, not quietly dropped.)
2. Its makers publish a **numeric accuracy claim** for a task, in the README, model card, documentation or an accompanying paper, with a URL we can cite.
3. We can obtain **independent public test data** for that task: data the system's own documentation does not list as a training source, with labels made by people.
4. It runs on CPU within a few minutes per exam.

We take every eligible system we find, in the order we find it. We do not look at any score before deciding whether a system is in. Target: at least 20 systems from at least 15 different makers. The final list, including systems that turned out not to be testable, is published with the results.

## Tasks in scope
Classification and labelling tasks where accuracy or a similar share is the published measure: language identification, text classification such as toxicity or sentiment, word-class tagging, named entity recognition, optical character recognition, and spelling or grammar checking. We exclude generative tasks, because there is no agreed correct answer to count.

## How each exam is run
- **Pass mark:** the claimed figure minus 0.05, fixed before scoring, exactly as in round 1.
- **Verdict:** supported if the whole 95% range is at or above the mark, not supported if the whole range is below it, otherwise cannot tell. Accuracy uses an exact range; grouped data (several items from one document or speaker) is treated as grouped, so repeated items do not count as extra evidence.
- **The system is run unmodified**, on its default settings, exactly as a buyer would.
- Where the claim is for a specific dataset the makers name, we say so, and we test on different data. A fail therefore means "this number did not hold on these new cases", never "the makers lied". Different datasets follow different labelling conventions, and that is one honest reason a claim can fail.

## What we will publish
For every system: maker, version, the claimed figure with its source URL, the test data with its licence, the number of cases, the measured figure with its range, and the verdict. Plus a single summary number: of the exams run under these rules, how many claims were supported, how many were not, and how many we could not tell. Counts are reported per system as well as per exam, so one model family in ten languages can never again look like ten systems.

## The AI's job, stated plainly
A language model reads each project's README, model card or paper and extracts the claim: the number, the task, the dataset it refers to, and the sentence it came from. Every extraction is shown next to its source sentence so a reader can check it. The AI does not decide any verdict. The verdict is arithmetic and statistics, as before.

## Limits we accept in advance
- Convenience sample, not a random sample of AI. We can only test what installs here and what publishes a number.
- Open-source projects are over-represented, because commercial vendors rarely publish a checkable figure. Any conclusion is about published open claims, not about products sold under contract.
- We cannot rule out that a system's training data overlaps our test data. Where a project lists its training sources, we check and say so.
