#!/usr/bin/env python3
"""Keep the rehydration path cheap enough that agents can afford to restart.

Every agent pays the rehydration path in full after each restart, compaction or
model swap, and with several agents running at once that cost is paid constantly.
The design that keeps it bounded -- a short always-read list, detail read only when
the next step needs it, no study notes on the path, few top-level docs -- is stated
in `thor-agent.md`, and in every project we have seen it drifts silently unless
something measures it.

This checks that design. It is a budget, not a style rule: exceeding one is a prompt
to shorten or split a document, or to move detail off the always-read path. Raise a
budget only as a recorded decision, with the new measurement written down.

Configure it for the project with a small JSON file, or with the flags below:

    {
      "docs": "docs",
      "topics": ["maths", "paper"],
      "always_read": ["thor-agent.md", "thor-contracts.md"],
      "per_topic": ["{topic}-agent.md", "{topic}-results-summary.md",
                    "{topic}-next-steps.md"],
      "topic_word_budget": 32000,
      "shared_word_budgets": {"thor-contracts.md": 15000},
      "top_level_doc_budget": 90
    }

    python3 tools/check_rehydration_budget.py --config tools/rehydration-budget.json
    python3 tools/check_rehydration_budget.py --docs docs --topic thor --topic-budget 20000

Exit status is 0 when every budget holds and 1 when one does not, so it can run in
a push gate or be called from a test. It reads files and prints; it changes nothing.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass, field
from pathlib import Path

# A word is roughly 4/3 tokens for the models we have used; close enough to reason about context.
TOKENS_PER_WORD = 4 / 3

DEFAULTS = {
    "docs": "docs",
    "topics": ["thor"],
    "always_read": ["thor-agent.md"],
    "per_topic": [
        "{topic}-agent.md",
        "{topic}-results-summary.md",
        "{topic}-next-steps.md",
    ],
    "topic_word_budget": 32_000,
    "shared_word_budgets": {},
    "top_level_doc_budget": 90,
}


@dataclass
class Config:
    docs: Path
    topics: list[str]
    always_read: list[str]
    per_topic: list[str]
    topic_word_budget: int
    shared_word_budgets: dict[str, int] = field(default_factory=dict)
    top_level_doc_budget: int = 90

    @classmethod
    def load(cls, args: argparse.Namespace) -> "Config":
        values = dict(DEFAULTS)
        if args.config:
            values.update(json.loads(Path(args.config).read_text()))
        if args.docs:
            values["docs"] = args.docs
        if args.topic:
            values["topics"] = args.topic
        if args.topic_budget:
            values["topic_word_budget"] = args.topic_budget
        return cls(
            docs=Path(values["docs"]),
            topics=list(values["topics"]),
            always_read=list(values["always_read"]),
            per_topic=list(values["per_topic"]),
            topic_word_budget=int(values["topic_word_budget"]),
            shared_word_budgets={k: int(v) for k, v in values["shared_word_budgets"].items()},
            top_level_doc_budget=int(values["top_level_doc_budget"]),
        )


def words(path: Path) -> int:
    return len(path.read_text(errors="ignore").split())


def rehydration_docs(config: Config, topic: str) -> list[Path]:
    names = [*config.always_read, *(name.format(topic=topic) for name in config.per_topic)]
    return [path for path in (config.docs / name for name in names) if path.exists()]


def check_topic_paths(config: Config) -> list[str]:
    """Each topic's always-read path must fit the budget."""

    problems = []
    for topic in config.topics:
        paths = rehydration_docs(config, topic)
        if not paths:
            problems.append(f"{topic}: no rehydration docs found under {config.docs}/ — check the configured names")
            continue
        sizes = sorted(((words(path), path.name) for path in paths), reverse=True)
        total = sum(size for size, _ in sizes)
        if total > config.topic_word_budget:
            breakdown = "\n      ".join(f"{size:>7,}  {name}" for size, name in sizes)
            problems.append(
                f"{topic}: rehydration path is {total:,} words (~{int(total * TOKENS_PER_WORD):,} tokens), "
                f"over the {config.topic_word_budget:,} budget. Shorten the largest doc or move detail "
                f"off the always-read path:\n      {breakdown}"
            )
        else:
            print(f"ok   {topic}: {total:,} words (~{int(total * TOKENS_PER_WORD):,} tokens) over {len(paths)} docs")
    return problems


def check_shared_docs(config: Config) -> list[str]:
    """A doc on every path has its size multiplied by the number of topics."""

    problems = []
    for name, budget in sorted(config.shared_word_budgets.items()):
        path = config.docs / name
        if not path.exists():
            problems.append(f"{name}: configured budget but the file is missing")
            continue
        size = words(path)
        if size > budget:
            problems.append(
                f"{name}: {size:,} words, over its {budget:,} budget, and it sits on all "
                f"{len(config.topics)} rehydration paths. Split it or move detail into the docs that need it."
            )
        else:
            print(f"ok   {name}: {size:,} words on all {len(config.topics)} paths")
    return problems


def check_no_study_notes(config: Config) -> list[str]:
    """Study notes are read when the work needs them, never during rehydration."""

    offenders = [
        f"{topic}: {path.name}"
        for topic in config.topics
        for path in rehydration_docs(config, topic)
        if path.name.startswith("study-") or path.parent.name.startswith("study-")
    ]
    if offenders:
        return ["study notes on the always-read path:\n      " + "\n      ".join(offenders)]
    print("ok   no study notes on any rehydration path")
    return []


def check_top_level_docs(config: Config) -> list[str]:
    """Many small top-level docs are themselves a rehydration cost."""

    top = sorted(path.name for path in config.docs.glob("*.md"))
    if len(top) > config.top_level_doc_budget:
        return [
            f"{len(top)} top-level docs in {config.docs}/, over the {config.top_level_doc_budget} budget. "
            "New per-topic detail belongs in a topic subdirectory."
        ]
    print(f"ok   {len(top)} top-level docs in {config.docs}/")
    return []


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--config", help="JSON config file; flags below override it")
    parser.add_argument("--docs", help="documentation directory, e.g. docs")
    parser.add_argument("--topic", action="append", help="topic/thread name; may repeat")
    parser.add_argument("--topic-budget", type=int, help="word budget for one topic's rehydration path")
    args = parser.parse_args(argv)

    try:
        config = Config.load(args)
    except (OSError, ValueError, KeyError) as error:
        print(f"check_rehydration_budget: bad configuration: {error}", file=sys.stderr)
        return 2
    if not config.docs.is_dir():
        print(f"check_rehydration_budget: no such directory: {config.docs}", file=sys.stderr)
        return 2

    problems = [
        *check_topic_paths(config),
        *check_shared_docs(config),
        *check_no_study_notes(config),
        *check_top_level_docs(config),
    ]
    for problem in problems:
        print(f"OVER {problem}", file=sys.stderr)
    if problems:
        print(
            f"\n{len(problems)} rehydration budget(s) exceeded. Shorten a doc, move detail off the "
            "always-read path, or raise the budget as a recorded decision.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
