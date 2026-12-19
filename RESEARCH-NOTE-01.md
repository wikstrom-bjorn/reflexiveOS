---
id: ROS-D019
trace_ids: ROS-T030
---

# Research note 01 · Whose activity does the workspace record?

**19 December 2026 · Single-workspace field observation · Exploratory**

A terminal produced 10,544 of 10,960 window records. A reader treating
each record as a shift of attention would count thousands of changes in a
period with only 252 transitions between application classes. The distinction
matters for a system that might later use these traces to decide when to
interrupt someone.

## ROS-T030

On 18–19 December 2026 we examined records from one Linux research
workspace during the first day of a passive observation pilot. We asked
which parts of the record could support a claim about the researcher's
work. The [measurement procedure](MEASUREMENT.md) documents the interval,
collection gap and checks. This is a measurement audit conducted after
inspection of the data. The [research protocol](PROTOCOL.md) defines the
separate tests of prediction, learning and judgement.

## What changes when the unit changes?

We ordered window records by timestamp and insertion order. Each adjacent
pair allowed us to ask whether the application class changed.

| Observation | Count | Denominator |
|---|---:|---:|
| Terminal records | 10,544 | 10,960 window records |
| Consecutive terminal records within the same clock second | 8,990 | 10,959 adjacent pairs |
| Changes of application class | 252 | 10,959 adjacent pairs |

The observer stores a new application and title combination when it differs
from the previous one. A terminal can change its title while the same task
continues. Multiple windows can also share an application class. Either
mechanism can generate records without a change of task. Conversely, someone
can move from writing code to reading a paper inside the same application.
The logs cannot tell us which explanation applies to an individual pair.

## Where did the text differences occur?

| Location | Before the gap | Recovery scan | Total | Share |
|---|---:|---:|---:|---:|
| Codex or Hermes directories | 404 | 178 | 582 | 87.3% |
| Research project | 34 | 22 | 56 | 8.4% |
| Other locations | 19 | 10 | 29 | 4.3% |
| **Total** | **457** | **210** | **667** | **100%** |

The two tool directories accounted for 88.4% of differences before the gap
and 84.8% in the recovery scan. The recovery batch alone cannot explain
their predominance. Location tells us where an observed difference occurred.
A person may edit a tool's configuration and an agent may edit a research
document. Neither authorship nor effort follows from the path.

## From a research question to a proposed test

Successive scans first showed changes to project handoff and governance
documents. Later snapshots introduced reciprocal reflexivity, reconsideration
of conclusions and the question of when assistance should leave judgement to
the researcher. A study design for independent judgement appeared alongside
that question. A subsequent snapshot included rehearsal materials.

This sequence gives us a candidate episode to investigate. It does not
identify who proposed the question, selected the criterion or retained the
ability to reverse the decision. A document can also become visible to the
observer long after the thinking that produced it.

## What the interruption revealed

After a restart, the observation timer was active with no next run.
Window events continued. A manual scan the following morning found 1,012
file changes and 210 text differences. It also restored a scheduled next
run. Intermediate revisions may have disappeared between scans.

The researcher asked about system health, investigated the missing scans
and changed the approval process for diagnostic commands. The resulting
observations now inform how we interpret the instrument itself. This is a
candidate example of reciprocal reflexivity. Establishing that feedback
improves a later decision requires a comparison we have yet to make.

**Scope.** One workspace, less than one day, interrupted sampling and no
independent task labels. We cannot estimate concentration, productivity,
authorship or learning from these counts. The [research insights](INSIGHTS.md)
set out competing explanations and tests.

<!-- auto-navigation -->
## Trace and backlinks

- ROS-T030 related documents — [ROS-D020 · INSIGHTS](INSIGHTS.md), [ROS-D021 · MEASUREMENT](MEASUREMENT.md)
- Linked from — [ROS-D020 · INSIGHTS](INSIGHTS.md), [ROS-D021 · MEASUREMENT](MEASUREMENT.md), [ROS-D014 · PROTOCOL](PROTOCOL.md), [ROS-D013 · README](README.md)
<!-- /auto-navigation -->
