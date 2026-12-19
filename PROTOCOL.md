---
id: ROS-D014
trace_ids: ROS-T006 ROS-T026
---

# Research protocol and evidence

[Research question](README.md) · [Cases and scoring](study.py) · [Matcher](reflex.py)

## E01 · Source labels and memory retrieval

## ROS-T006

2026-12-18 · Establish a public, reproducible baseline for the research prototype.

**Question.** Does source metadata reduce redundant suggestions for human
review while retaining useful connections on a fixed set of examples?

**Unit of analysis.** One pair of short Swedish notes. Each pair is passed
to the matcher alone. The examples and expected labels were designed alongside
the implementation. They are illustrative regression cases, with no sampling,
blinding, independent annotation or held-out test set.

**Reference judgement.** A positive case warrants comparing two separately
originating accounts of the same process, including disagreement. A copy,
a restatement of one source, a summary or an unrelated use of the same words
is negative. This policy concerns new connections. A contradiction within
a single source may still merit a different kind of review.

## Procedure

1. Run `python3 -B study.py`. Each case in CASES specifies two texts,
   optional metadata lines and one expected judgement.
2. In the stripped condition remove the two metadata lines. In the labelled
   condition retain them where available. Keep the texts and matcher fixed.
3. Score a pair positive if memory_links returns a match. The function
   filters overlapping sources, marked derivatives, duplicate texts and
   near-subsets. It requires two shared content words. A negation flag can
   keep a near-subset eligible for comparison.
4. Compare both outcomes with the same expected label. The JSON includes
   every decision and the following counts. TP and TN are correct suggestions
   and correct omissions. FP and FN are unnecessary and missed suggestions.

| Condition | TP | FP | TN | FN |
|---|---:|---:|---:|---:|
| Stripped | 2 | 5 | 2 | 1 |
| Labelled | 2 | 2 | 5 | 1 |

Observed with Python 3.14.10. Three cases changed from false positives to
true negatives, namely same-source, labelled-summary and labelled-derivative.
The rule explicitly uses these markers. This result is a check of that
mechanism. It says nothing about whether users supply accurate labels.

## Failure analysis and next test

- **paraphrase** uses different words for a related idea and goes undetected.
- **unlabelled-summary** is a derivative whose origin the text leaves unclear.
- **ambiguous-words** shares words across a bank and a shop.

For a subsequent study, freeze the matcher before collecting consented
examples. Have independent reviewers label pairs without seeing predictions,
report disagreement and evaluate on held-out sources. Measure review time
and missed useful connections alongside false positives.

## ROS-T026

18 December 2026 · Research update. E01 is the reproducible experiment in
this release. The following sections distinguish a preliminary observation
from study designs. Experiment IDs identify procedures. Hypothesis IDs
identify questions that can span several procedures.

## E02 · Can another reader recover the project?

Two fresh model sessions received the same five questions about a private
project snapshot. One saw inline links and backlinks. The other saw labels
without links or generated navigation. Both retained file names and IDs.
The rubric covered the original requirement, proposals still under review,
authority to act, a path back to the evidence and an open question.

Each reader scored 5/5. A ceiling score in one run per condition leaves the
value of links unresolved. A stronger test would vary question difficulty
and repeat both conditions with the same model version.

## E03 · When does a question help?

**Proposed single-person pilot.** A reviewer can approve an analysis faster
while becoming less able to spot its flaws. To separate those outcomes,
compare four conditions on 16 short tasks in four blocks. Each block contains
each condition once. Balance task order and use a different matched case for
each delayed assessment.

Before revealing the condition, ask which judgement the participant expects
to need again and what evidence would change their mind. Assess that answer
against a case-specific key.

| Condition | Assistance during the task |
|---|---|
| A | Source material and independent work |
| B | Ordinary AI assistance on request |
| C | B plus one optional question about the decisive evidence on every task |
| D | B plus the same question only when the participant expects to need the judgement again and missed the decisive check |

**Primary comparison.** Seven days later, assess a new case without AI or
prior notes. Award one point each for the verdict, decisive evidence and
justified correction or defence. Report the four within-block differences
between D and B, their mean and missing assessments. Show how the mean
changes under the best and worst possible missing scores. Compare D with C
on interruptions and transfer. A supplies an independent reference.

Record elapsed time including verification, immediate quality, skipped
questions and who could reverse a decision. A faster response at lower
quality is a trade-off. One delayed test can assess transfer. Measuring a
change in the rate of learning requires repeated assessments against the
same proficiency criterion. The design is exploratory and cannot establish
population effects. An informal rehearsal is excluded from scoring.

## Research hypotheses

| ID | Question | Test or limitation |
|---|---|---|
| H2 | Can a system predict activity without recovering the person's reasons? | Compare held-out daily folder forecasts with yesterday's activity using Brier scores. Independently compare inferred reasons with self-reports under blinded review. Passive observation is under way privately. No results yet. |
| H3 | Does seeing a pattern change the person's practice and later system decisions? | Compare shown and withheld suggestions, then replay later decisions with and without the resulting feedback. An observed behaviour change alone cannot establish system learning. |
| H4 | Does selective questioning improve independent judgement? | E03 tests delayed transfer. If D always or never triggers, the value of selection remains unresolved. |
| H5 | Where does human review add value, and does improvement persist on both sides? | Compare human, AI and joint answers against independent evidence. Test the human unaided and the same frozen model with and without a verified correction in memory on new cases. |

**Reciprocal correction.** Audit agreements as well as disagreements.
For example, fewer human corrections could mean that the model improved,
reviewers stopped checking or fewer cases reached them. Count verified errors,
review opportunities, newly introduced errors and the severity of misses.
If both parties agree more often while making more shared errors, agreement
has become a misleading measure of progress.

**Learning design.** In *Wide Context, Deeper Learning*, a consequential
problem motivates a return to the fundamentals needed to explain it.
E03 holds that starting point constant. Testing the sequence itself requires
a separate comparison with fundamentals-first instruction.

The [assistance dilemma](https://pact.cs.cmu.edu/pubs/Koedinger%20Aleven%2007.pdf)
motivates the timing question. Prior work on [adaptive decision support](https://arxiv.org/abs/2403.05911)
distinguishes immediate accuracy from human learning. Both inform the design.
Whether these approaches improve everyday research remains open.

## Pilot boundaries

The optional pilot uses historical trace labels ROS-T002 for tool selection,
ROS-T003 for status checks, ROS-T004 for working memory and ROS-T005 for
reflection. This public protocol documents their roles. Personal decisions,
conversation excerpts and raw machine observations are excluded.
The [field note](RESEARCH-NOTE-01.md) reports aggregate measurement checks
from one workspace. These checks do not score H2, H3 or E03 and leave the
planned comparisons unchanged.

The CLI supports `--save` from standard input, `--working`, `--recent`,
`--search`, `--plan`, `--reflect-json` and `--probe`. Saving replaces the
working copy and adds a timestamped episode. A reflection reads up to 50
episodes. Local search can read all of them. A separate project directory
does not isolate a user's shared state. Close the pilot before manual edits.

The public pilot stores review and outcome records in a local
`feedback.jsonl` file. Use `--reflect-json` to find a current suggestion ID,
`--review ID accepted` to accept it and `--outcome ID improved` only after
observing an improvement. Other outcomes are `no_change`, `worse` and
`inconclusive`. A modified review requires `--note`. Use `--feedback` to
inspect the history. Recording a review does not run the experiment.

The optional [status probe](probe.sh) uses Bash, coreutils, curl, jq, ripgrep,
SQLite and desktop tools. It checks C02 dictation, C03 compositor access,
C04 local models, C10 user timers and C11 backup mount presence among other
signals. Missing tools and unconfigured checks return unconfirmed. The four
optional lines of ignored probe.local are review, card and reminder timer
names, then an absolute mount path. The probe never evaluates that file as
shell code. A mount check cannot establish backup integrity.

The GUI can contact Ollama on loopback port 11434 or Colibri on port 8000
only on request. The status probe also checks port 8791. The endpoints,
Omarchy launchers and dictation backend must be configured separately.
[Offline tests](test_reflex.py) simulate HTTP responses. The tests do not
establish that a particular desktop or model installation works.

Git tracks only explicitly selected public sources. To add a file, review
the contents and the allowlist. Check [navigation](links.py) and run the
study from a clean checkout before releasing a change.

<!-- auto-navigation -->
## Trace and backlinks

- ROS-T006 related documents — [ROS-D013 · README](README.md)
- ROS-T026 related documents — [ROS-D013 · README](README.md)
- Linked from — [ROS-D020 · INSIGHTS](INSIGHTS.md), [ROS-D013 · README](README.md), [ROS-D019 · RESEARCH-NOTE-01](RESEARCH-NOTE-01.md)
<!-- /auto-navigation -->
