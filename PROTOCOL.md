---
id: ROS-D014
trace_ids: ROS-T006
---

# E01 · Source labels and memory retrieval

[Research question](README.md) · [Cases and scoring](study.py) · [Matcher](reflex.py)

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

## Pilot boundaries

The optional pilot uses historical trace labels ROS-T002 for tool selection,
ROS-T003 for status checks, ROS-T004 for working memory and ROS-T005 for
reflection. This public protocol documents their roles. Personal decisions,
conversation excerpts and machine observations are excluded.

The CLI supports `--save` from standard input, `--working`, `--recent`,
`--search`, `--plan`, `--reflect-json` and `--probe`. Saving replaces the
working copy and adds a timestamped episode. A reflection reads up to 50
episodes. Local search can read all of them. A separate project directory
does not isolate a user's shared state. Close the pilot before manual edits.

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
- Linked from — [ROS-D013 · README](README.md)
<!-- /auto-navigation -->
