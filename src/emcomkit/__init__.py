# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 emcomkit contributors
"""emcomkit: a toolkit for emergent-communication (Lewis signaling) experiments.

A small, dependency-light toolkit for referential signaling games, in which a
sender and receiver invent a shared code from scratch:

* :class:`SymbolChannel` -- an invented, non-natural-language vocabulary of ``V``
  integer symbols in fixed-length ``L`` messages (the clean-room channel).
* :class:`SignalingEnv` -- the referent space: unstructured ``flat`` one-hots or a
  structured attribute x value ``grid`` that gives referents a distance metric.
* :func:`topographic_similarity` / :func:`convention_stability` /
  :func:`transmission_fidelity` -- pure metrics for compositionality, convention
  formation, and a convention surviving agent turnover.
* :func:`format_convention` / :func:`format_exchanges` / :func:`convention_rows` --
  human-readable transcripts of the exchange.

Extracted from the Beetle-Box research framework
(https://github.com/beetle-box); remains Apache-2.0.
"""

from __future__ import annotations

from emcomkit.channels import SymbolChannel
from emcomkit.metrics import (
    convention_stability,
    topographic_similarity,
    transmission_fidelity,
)
from emcomkit.referents import SignalingEnv
from emcomkit.transcript import (
    convention_rows,
    format_convention,
    format_exchanges,
)

__all__ = [
    "SignalingEnv",
    "SymbolChannel",
    "convention_rows",
    "convention_stability",
    "format_convention",
    "format_exchanges",
    "topographic_similarity",
    "transmission_fidelity",
]

__version__ = "0.1.0"
