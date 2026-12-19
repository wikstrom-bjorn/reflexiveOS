---
id: ROS-D020
trace_ids: ROS-T030
---

# Research insights · When the observer becomes part of the work

**19 December 2026** · Derived from [research note 01](RESEARCH-NOTE-01.md).
These are hypotheses for future tests. No collection rule, model or study
condition changed as a result of this analysis.

## 1. A useful prediction can have the wrong explanation

Imagine a tool that refreshes its files each time the researcher opens a
terminal. A model could learn to predict the next folder change reliably,
even on a day when the researcher's question changes completely.

**H2 · Proposed check.** Score the same held-out days twice, once with all
eligible paths and once with tool directories separated in both training
and evaluation. Report the changed target prevalence and compare each run
with its own persistence baseline. Keep the independent assessment of
reasons separate. If the advantage persists on researcher-labelled tasks,
the tool-activity explanation becomes less persuasive.

## 2. A burst can happen inside a single task

The 8,990 same-second terminal pairs make raw event volume a poor basis for
deciding when to offer help. A long quiet interval is equally ambiguous.
It might contain sustained reading, time away or failed collection.

**Proposed check.** In a later authorised study, compare raw records,
application-class changes and independently identified task boundaries
over the same intervals. Count both missed boundaries and false alarms.
Leave intervals with unknown coverage unscored. The current data provide
no validated threshold for interrupting someone.

## 3. Repairing the instrument changes the evidence

The missing scan prompted a review of who could authorise a diagnostic
action. Once access changed, the system could report the timer state
directly. A later analysis might mistake this improvement in observability
for an improvement in the researcher's performance.

**H3 · Proposed check.** Keep a dated record of changes to access and
collection. Compare decisions made with the same evidence available.
Where possible, replay a later decision with and without the earlier
feedback. A difference that disappears when access is held constant would
weaken the claim that the system learned from feedback.

## 4. Trace decisions through revisions

The project record links a question about judgement to an experimental
design. It leaves open who supplied the decisive criterion.

**E03 · Proposed check.** For consecutive eligible episodes, preserve the
initial question, criterion, contrary evidence and final decision. Attribute
each step separately to a person, a model, both or an unknown source. Include
abandoned episodes and report missing evidence before interpreting the rest.
Use the delayed independent task in the [protocol](PROTOCOL.md) to assess
whether the person can still detect and correct an error.

The [measurement guide](MEASUREMENT.md) gives the counting rules behind
these interpretations. None of the proposed checks has been scored here.

<!-- auto-navigation -->
## Trace and backlinks

- ROS-T030 record — [ROS-D019 · RESEARCH-NOTE-01](RESEARCH-NOTE-01.md)
- Linked from — [ROS-D021 · MEASUREMENT](MEASUREMENT.md), [ROS-D013 · README](README.md), [ROS-D019 · RESEARCH-NOTE-01](RESEARCH-NOTE-01.md)
<!-- /auto-navigation -->
