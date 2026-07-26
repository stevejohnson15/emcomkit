# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 emcomkit contributors
from emcomkit import transcript


def test_convention_rows_flags_collisions():
    # Referents 0 and 1 both map to message [3] -> a collision.
    mapping = [[3], [3], [5]]
    guesses = [0, 0, 2]
    rows = transcript.convention_rows(mapping, guesses)
    assert rows[0]["collision_with"] is None
    assert rows[1]["collision_with"] == 0
    assert rows[2]["collision_with"] is None
    assert rows[0]["correct"] is True
    assert rows[1]["correct"] is False  # guessed 0, is 1


def test_format_convention_reports_count():
    text = transcript.format_convention([[0], [1]], [0, 1], step=800, accuracy=1.0)
    assert "2/2 referents correctly communicated" in text
    assert "step 800" in text


def test_format_exchanges_renders_trials():
    exchanges = [
        {"referent": 3, "message": [6], "guess": 3, "correct": True},
        {"referent": 1, "message": [2], "guess": 5, "correct": False},
    ]
    text = transcript.format_exchanges(exchanges)
    assert "trial" in text
    assert "referent 3" in text and "s6" in text
