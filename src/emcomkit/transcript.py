# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 emcomkit contributors
"""Human-readable transcripts of a signaling exchange.

Two views of the same game:

* **Convention snapshot** -- for every referent, what the sender says and what the
  receiver guesses back, at one moment in training. Watching these snapshots
  across steps shows the shared convention forming: early on, referents *collide*
  (two referents get the same message) and the receiver misses; later the code
  settles into a clean, agreed mapping.

* **Exchange log** -- individual trials rendered as a back-and-forth line
  ("referent 3 -> sender says s6 -> receiver hears s6 -> guesses 3 [OK]"). This is
  the per-trial "chatter," including the stochastic exploration early in training.

These are pure formatters: they turn already-collected mappings, guesses, and
exchange records into text, with no dependency on how those records were logged.
"""

from __future__ import annotations

from typing import Any

_OK, _NO = "OK", "x"


def _render_message(message: list[int]) -> str:
    return "-".join(f"s{int(s)}" for s in message)


def convention_rows(mapping: list[list[int]], guesses: list[int]) -> list[dict[str, Any]]:
    """Per-referent exchange rows, flagging message collisions and misses."""
    seen: dict[str, int] = {}
    rows = []
    for r, (msg, guess) in enumerate(zip(mapping, guesses, strict=True)):
        key = _render_message(msg)
        collides_with = seen.get(key)
        seen.setdefault(key, r)
        rows.append({
            "referent": r,
            "message": msg,
            "message_str": key,
            "guess": guess,
            "correct": r == guess,
            "collision_with": collides_with,  # earlier referent sharing this message
        })
    return rows


def format_convention(mapping: list[list[int]], guesses: list[int], *,
                      step: int | None = None, accuracy: float | None = None) -> str:
    """Render one convention snapshot as an aligned table."""
    rows = convention_rows(mapping, guesses)
    header = "convention snapshot"
    if step is not None:
        header += f" @ step {step}"
    if accuracy is not None:
        header += f"  (accuracy {accuracy:.3f})"
    lines = [header, "  referent  sender says   receiver guesses   result"]
    for row in rows:
        flag = _OK if row["correct"] else _NO
        note = ""
        if row["collision_with"] is not None:
            note = f"   <- collides with referent {row['collision_with']}"
        lines.append(f"  {row['referent']:>8}  {row['message_str']:>11}   "
                     f"{row['guess']:>16}   [{flag}]{note}")
    n_correct = sum(r["correct"] for r in rows)
    lines.append(f"  {n_correct}/{len(rows)} referents correctly communicated")
    return "\n".join(lines)


def format_exchanges(exchanges: list[dict[str, Any]]) -> str:
    """Render a list of individual trials as back-and-forth lines."""
    lines = ["exchange log (individual trials):"]
    for i, ex in enumerate(exchanges):
        flag = _OK if ex["correct"] else _NO
        lines.append(f"  trial {i:>3}: referent {ex['referent']} "
                     f"-> sender says {_render_message(ex['message'])} "
                     f"-> receiver guesses {ex['guess']}  [{flag}]")
    return "\n".join(lines)
