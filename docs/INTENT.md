# Intent-driven documentation

Status: proposed engineering standard; not an empirical finding or formal proof.

## Purpose
Preserve the reasons behind implementation decisions so humans, models and tools can inspect and challenge them. The research question and existing experiment identifiers remain governed by the root PROTOCOL.md. Do not equate faster work with improved independent judgement.

## Required documentation
For consequential functions document purpose, rationale, inputs, outputs, side effects, authority boundary, invariants, failure modes, non-goals and evidence or tests. Distinguish intended guarantees from observed implementation and unresolved limitations. Avoid comments that merely repeat syntax. Use English for shared technical documentation; preserve Swedish interface text.

## Traceability
Use existing ROS-T identifiers where applicable. Keep root document metadata and generated navigation consistent with links.py. New nested documentation is not automatically included in that root navigation. Do not publish private traces or personal records.

## Candidate contracts (not formally verified)
- INV-01: plan returns only an allowlisted action or no action; it does not execute.
- INV-02: reflection does not invoke models, execute plans or change matcher rules.
- INV-03: review and reported outcome remain separate; outcome requires an accepted or modified review in the loaded history.
- INV-04: save creates a new episode before replacing the working copy; do not claim atomic multi-file persistence.
- INV-05: model-context search excludes personal episodes; user-entered questions can still contain sensitive data.

Candidate Rattle targets: pure action recognition and review/outcome transition validation. Model filesystem, concurrency, caller trust and GUI authorization explicitly before claiming stronger guarantees. Rattle is optional research tooling, not a runtime dependency.

## Change review
Run the existing offline tests, synthetic study and navigation check. Compare executable behavior before and after documentation-only changes. Require human review for changed invariants or research claims. Mark untested properties as such.

## Proposed research extension
Compare conventional documentation, intent-driven documentation and intent plus formal contracts using frozen tasks, repeated model runs, blinded scoring and independently defined invariant violations. Record time, correctness and intent preservation separately. Assign a new experiment identifier only after checking the existing protocol; E03 is already reserved.
