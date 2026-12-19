---
id: ROS-D021
trace_ids: ROS-T030
---

# Measurement guide · Field note 01

This guide documents the [field observation](RESEARCH-NOTE-01.md) of
18–19 December 2026. The release includes aggregates, counting rules
and a synthetic example. The local observer, source records and private
archive remain outside the repository. Readers can check the calculations
and logic. Independent replication of the field counts requires access to
the original observations.

## Sampling and coverage

The analysis used Python's standard library and SQLite in read-only mode.
Select event times from 18 December 11:58:00 inclusive to 19 December
07:09:47 exclusive, local time (UTC+01:00). The upper bound includes the
second when the manual recovery scan finished. This is a fixed interval
across one restart. It includes periods without observed activity.

| Channel | Meaning of time | What can go missing |
|---|---|---|
| Window | Local receipt of an application/title event, to the second | Time away, collector downtime, work within one unchanged title |
| File and text | Detection during a scan, normally every 15 minutes | Intermediate versions, edits reversed between scans |
| Shell | Discovery of new history entries | Commands absent from history, exact execution time |
| Browser | Recorded visit time, even if imported later | Visits absent from the source history |

The last scheduled scan finished at 16:00:33 on 18 December. The timer
started again after reboot but had no next deadline at inspection. The
manual scan ran from 07:09:25 to 07:09:46 on 19 December. Treat the
intervening period as a gap in scheduled scans. Other channels had their
own coverage. A blank interval cannot establish inactivity.

The recovery scan reported 1,012 file changes, 210 text differences,
four shell entries and 59 imported visits. A group can represent many
changed files. A text difference can describe one of those same files.
Adding the counts would double-count activity. Imported visits may have
occurred hours before import.

## Window pairs

1. Filter to window records and order by event time, then SQLite row ID
   to break ties. Retain all class labels, including empty values.
2. Pair each record after the first with the immediately preceding window
   record. Count unequal application-class strings as transitions.
3. Separately count pairs with class `foot` on both sides and equal
   second-resolution timestamps. The pair count can include overlapping
   pairs. Timestamp equality means a shared clock second.
4. Repeat step 2 after discarding pairs whose gap exceeds each limit.
   Never reconnect the records on either side of a discarded pair.

| Maximum interval | Eligible pairs | Unequal classes |
|---|---:|---:|
| Unrestricted | 10,959 | 252 |
| 30 minutes | 10,955 | 251 |
| 5 minutes | 10,947 | 248 |
| 1 minute | 10,903 | 237 |

These descriptive checks test how much long gaps affect the count. They
do not validate a session definition. Insertion order cannot resolve the
true timing of events within a second.

### Synthetic check

Run with Python 3.10 or later. Times are integer seconds. Three consecutive
terminal records in one second produce two terminal pairs.

```python
events = [(0, "foot"), (0, "foot"), (0, "foot"),
          (5, "browser"), (130, "foot")]
pairs = list(zip(events, events[1:]))
assert len(pairs) == 4
assert sum(a != b for (t, a), (u, b) in pairs) == 2
assert sum(t == u and a == b == "foot" for (t, a), (u, b) in pairs) == 2
assert sum(a != b for (t, a), (u, b) in pairs if u - t <= 60) == 1
```

## Text differences

Count each recorded text difference once, including repeated changes to
the same path. Compare home-relative path prefixes in this order.

1. Tool directories — `.codex/` or `.hermes/`.
2. Research project — `Work/reflexive-os/`.
3. Other — every remaining path.

The observer compares eligible saved text with its previous retained
version. A first comparison can use an empty baseline. A difference may
therefore include older material. Deletions do not produce text differences.
The split by local date separates the 457 earlier differences from the
210 detected in the single recovery scan. Divide each category total by
667 and round to one decimal place.

For the qualitative sequence, inspect the order of observed changes to
research questions, decision headings and study materials. Keep changes
first detected after the gap in a separate batch. Avoid assigning intent
or authorship from path names, time proximity or document order.

## Verification and release

We repeated the pair counts from the frozen time interval and reconciled
the recovery total with the service summary and the change in cumulative
text differences (667 − 457 = 210). A scheduled deadline appeared after
manual activation. A subsequent automatic run and restart resilience
require separate checks. No repair is claimed here.

The public account omits window titles, URLs, commands, text excerpts,
individual event rows and personal identifiers from the observations.
See the [interpretation limits and proposed tests](INSIGHTS.md).

<!-- auto-navigation -->
## Trace and backlinks

- ROS-T030 record — [ROS-D019 · RESEARCH-NOTE-01](RESEARCH-NOTE-01.md)
- Linked from — [ROS-D020 · INSIGHTS](INSIGHTS.md), [ROS-D013 · README](README.md), [ROS-D019 · RESEARCH-NOTE-01](RESEARCH-NOTE-01.md)
<!-- /auto-navigation -->
