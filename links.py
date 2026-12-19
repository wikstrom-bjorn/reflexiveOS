"""Rebuild project navigation from authored links and trace IDs."""
import argparse
import os
import re
from pathlib import Path

START = "<!-- auto-navigation -->"
END = "<!-- /auto-navigation -->"
ROOT = Path(__file__).resolve().parent
PUBLIC = {ROOT / name for name in ("README.md", "PROTOCOL.md", "RESEARCH-NOTE-01.md",
                                  "INSIGHTS.md", "MEASUREMENT.md")}


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def main(check):
    ids, owners, docs, traces, incoming = {}, {}, {}, {}, {}
    for p in sorted(ROOT.glob("*.md")):
        require(not p.is_symlink() and p.resolve().is_relative_to(ROOT), f"Unsafe path: {p}")
        original = p.read_text()
        body, marker, tail = original.partition(START)
        require(not marker or (tail.rstrip().endswith(END) and tail.count(END) == 1
                and START not in tail), f"Unexpected navigation block in {p}")
        meta = re.match(r"---\nid: (ROS-D[0-9]{3,})\ntrace_ids: (ROS-T[0-9]{3,}(?: ROS-T[0-9]{3,})*)\n---\n", body)
        require(meta, f"Invalid metadata: {p}")
        key, trace = meta.groups()
        require(key not in ids.values(), f"Duplicate ID: {key}")
        ids[p], traces[p], incoming[p] = key, trace.split(), set()
        docs[p] = original, body.rstrip()
        for t in re.findall(r"^## (ROS-T[0-9]{3,})$", body, re.M):
            require(t not in owners and t in traces[p], f"Invalid trace owner: {t}")
            owners[t] = p
    require(docs, "No project documents")
    for p, (_, body) in docs.items():
        for t in traces[p]:
            require(t in owners, f"Unknown trace: {t} in {p.name}")
            require(p not in PUBLIC or owners[t] in PUBLIC, f"Private trace in {p.name}")
        for ref in re.findall(r"\[[^\]\n]*\]\(([^)\n]*)\)", body):
            if ref.startswith(("https://", "http://")):
                continue
            target = (p.parent / ref).resolve()
            require(p not in PUBLIC or target in PUBLIC or
                    (target.parent == ROOT and target.name in {"study.py", "test_reflex.py", "reflex.py", "links.py", "probe.sh", "reflexive-os"}),
                    f"Non-public link in {p.name}")
            require(not Path(ref).is_absolute() and target.is_file(), f"Broken link: {p.name} -> {ref}")
            # Never write private document names into release files.
            if target in incoming and target != p and (target not in PUBLIC or p in PUBLIC):
                incoming[target].add(p)
    stale = []
    for p, (original, body) in docs.items():
        def link(q):
            return f"[{ids[q]} · {q.stem}]({os.path.relpath(q, p.parent)})"
        lines = [body, "", START, "## Trace and backlinks", ""]
        for t in traces[p]:
            if owners[t] == p:
                members = [link(q) for q in docs if q != p and t in traces[q]
                           and (p not in PUBLIC or q in PUBLIC)]
                lines.append(f"- {t} related documents — " + (", ".join(members) or "none"))
            else:
                lines.append(f"- {t} record — {link(owners[t])}")
        refs = [link(q) for q in sorted(incoming[p])]
        lines += ["- Linked from — " + (", ".join(refs) or "none"), END, ""]
        result = "\n".join(lines)
        if result != original:
            stale.append(p.name)
            if not check:
                p.write_text(result)
    require(not check or not stale, f"Stale navigation: {stale}")
    print(f"{len(docs)} documents, {len(owners)} traces, "
          f"{sum(map(len, incoming.values()))} directed links, {len(stale)} updated")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    main(parser.parse_args().check)
