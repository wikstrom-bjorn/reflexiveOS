---
id: ROS-D013
trace_ids: ROS-T006
---

# reflexiveOS

An experimental Linux workspace for studying how people and language models
can share working memory, inspect evidence and decide when to act.

**Research question.** How much can the organisation of context, memory and
verification improve the quality of human–computer work when the underlying
model stays the same?

This repository contains a small research prototype and a reproducible
experiment. The prototype runs on top of Linux. The first experiment isolates
one part of the question without calling a model.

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
retrieval rule avoid suggesting copies as new connections. The same ten pairs
are evaluated twice. False positives fall from five to two on these fixtures.
The matcher still misses a paraphrase and confuses two unrelated situations.

These are deliberately constructed examples. They cannot establish an effect
on real research, productivity or model reasoning.

## What the pilot does

- A person saves a working note and can recover earlier versions as Markdown.
- A local matcher proposes pairs of notes to compare. It can also point out
  a change between two system checks. Each suggestion names its inputs.
- Two Swedish app commands can be proposed. A separate confirmation in the
  desktop interface is required to send a launch request.

The design draws on [Interpretable Context Methodology](https://arxiv.org/abs/2603.16021).
The wider hypothesis about the operating system as an agent harness remains open.

## Explore the interface

```sh
python3 -IB reflex.py --help
python3 -IB reflex.py --plan 'Öppna terminalen'
python3 -IB reflex.py --reflect
```

The optional Swedish desktop pilot uses GTK 4 and PyGObject. On an Omarchy
desktop with both installed, run `./reflexive-os` from the clone. The GUI
and optional local endpoints are outside the synthetic study.

**Privacy.** The pilot reads and writes plain text under
`~/.local/state/reflexive-os/`. Use an isolated test account for experiments.
The two model buttons send the full editor contents and selected project
excerpts to local HTTP endpoints. Only use them with trusted services.
See [scope, data handling and limitations](PROTOCOL.md).

<!-- auto-navigation -->
## Trace and backlinks

- ROS-T006 record — [ROS-D014 · PROTOCOL](PROTOCOL.md)
- Linked from — [ROS-D014 · PROTOCOL](PROTOCOL.md)
<!-- /auto-navigation -->
