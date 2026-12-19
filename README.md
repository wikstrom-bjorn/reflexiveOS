---
id: ROS-D013
trace_ids: ROS-T006 ROS-T026
---

# reflexiveOS

**Can AI help people work faster and still leave them better able to
question the result a week later?**

reflexiveOS is a Linux research prototype for studying how people and
language models share working memory, evaluate evidence and decide who
should do what. It runs on an existing desktop.

We use *accelerated intelligence* as a working hypothesis. A person may
learn to catch a model's mistake. A system may reuse a verified human
correction on a later task. Independent evidence can overturn both
judgements. We plan to assess these outcomes separately. A faster answer
today can coexist with weaker independent judgement tomorrow.

## Field observation · 19 December 2026

A single workspace produced 10,960 window records and 252 changes of
application class. Two tool directories accounted for 582 of 667 text
differences. How much can those traces tell us about the person at work?

- [Research note 01](RESEARCH-NOTE-01.md) reports the observations and the sampling gap.
- [Research insights](INSIGHTS.md) covers competing explanations and proposed tests.
- [Measurement guide](MEASUREMENT.md) gives counting rules, sensitivity checks and a synthetic example.

## Research status · 19 December 2026

| Study | Evidence so far | What this repository provides |
|---|---|---|
| E01 · Source labels | In ten synthetic pairs, false positives fell from five to two. | [Runnable study](study.py) and [scoring protocol](PROTOCOL.md) |
| E02 · Project handoff | One reader per condition scored 5/5. The test could not distinguish the effect of links. | Design and limits only. The original task used private records. |
| E03 · Independent judgement | Four assistance conditions and a seven-day follow-up are planned. No scored sessions yet. | A protocol summary. The assessment items and keys are withheld. |

The [research protocol](PROTOCOL.md) describes the hypotheses, including
how to distinguish better predictions, human learning and system memory.
The public release includes the local pilot and E01. Background observation
and the personal research archive remain outside this release.

## Reproduce the first experiment

From the repository root, use Python 3.10 or later. These commands use the
standard library and synthetic Swedish examples. They require no account,
network, personal notes or GPU.

```sh
python3 -B study.py
python3 -B -m unittest -v test_reflex
python3 -B links.py --check
```

[Experiment E01](PROTOCOL.md) asks whether retaining source labels helps a
retrieval rule avoid suggesting copies as new connections. Each pair is evaluated twice.
The matcher still misses a paraphrase and confuses two unrelated situations.

These are deliberately constructed examples. They cannot establish an effect
on real research, productivity or model reasoning.

## What the pilot does

- A person saves a working note and can recover earlier versions as Markdown.
- A local matcher proposes pairs of notes to compare. It can also point out
  a change between two system checks. Each suggestion names its inputs.
- Users can accept, modify or reject a suggestion and later record what
  happened. These reports do not automatically change the rules.
- Two Swedish app commands can be proposed. A separate confirmation in the
  desktop interface is required to send a launch request.

The design draws on [Interpretable Context Methodology](https://arxiv.org/abs/2603.16021).
The wider hypothesis about the operating system as an agent harness remains open.

## Explore the interface

```sh
python3 -IB reflex.py --help
python3 -IB reflex.py --plan 'Öppna terminalen'
python3 -IB reflex.py --reflect
python3 -IB reflex.py --feedback
```

The optional Swedish desktop pilot uses GTK 4 and PyGObject. On an Omarchy
desktop with both installed, run `./reflexive-os` from the clone. The GUI
and optional local endpoints are outside the synthetic study.

**Privacy.** The pilot reads and writes plain text under
`~/.local/state/reflexive-os/`. Notes, reviews and outcomes can contain
sensitive text. Use an isolated test account for experiments.
The two model buttons send the full editor contents and selected project
excerpts to local HTTP endpoints. Only use them with trusted services.
See [scope, data handling and limitations](PROTOCOL.md).

<!-- auto-navigation -->
## Trace and backlinks

- ROS-T006 record — [ROS-D014 · PROTOCOL](PROTOCOL.md)
- ROS-T026 record — [ROS-D014 · PROTOCOL](PROTOCOL.md)
- Linked from — [ROS-D014 · PROTOCOL](PROTOCOL.md)
<!-- /auto-navigation -->
