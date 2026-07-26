<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright (c) 2026 emcomkit contributors -->

# emcomkit

**An emergent-communication toolkit** — invented symbol channels, referent
generators, and compositionality metrics for referential (Lewis) signaling
games, in which a sender and receiver invent a shared code from scratch. Pure
NumPy plus SciPy.

emcomkit encodes one discipline: the channel carries *invented*, non-natural-
language symbols (there is no inherited meaning to smuggle in), the referent
space either is unstructured (`flat`) or carries a real distance metric (`grid`),
and the metrics that score the emergent code are pure functions with no baked-in
pass/fail thresholds — so scoring stays honest.

## Install

```bash
pip install emcomkit   # or: uv add emcomkit
```

## Quickstart

```python
import numpy as np
from emcomkit import (
    SymbolChannel,
    SignalingEnv,
    topographic_similarity,
    convention_stability,
    format_convention,
)

# An invented vocabulary of V=2 symbols in messages of length L=2 (bandwidth 4),
# over a structured referent space: 2 attributes x 2 values = 4 referents.
channel = SymbolChannel(vocab_size=2, message_length=2)
env = SignalingEnv(mode="grid", num_attributes=2, num_values=2)

# A perfectly compositional code: each symbol position encodes one attribute.
mapping = [list(env.attributes_for(i)) for i in range(env.num_classes)]

topsim = topographic_similarity(mapping, env, channel)
print(topsim)  # {'applicable': True, 'rho': 1.0, ...}

# How frozen was the referent->message convention across the last few evals?
evals = [{"mapping": mapping} for _ in range(4)]
print(convention_stability(evals, window=3))  # 1.0

print(format_convention(mapping, guesses=list(range(env.num_classes)), step=3000, accuracy=1.0))
```

## API

| Function / class | Purpose |
|---|---|
| `SymbolChannel(vocab_size, message_length)` | An invented discrete symbol channel; `bandwidth` (`V**L`), `contains`, `message_distance` (Hamming), `render`. |
| `SymbolChannel.from_config(cfg)` | Build from any object exposing `.vocab_size` / `.message_length`. |
| `SignalingEnv(mode, num_referents, num_attributes, num_values)` | Referent generator: unstructured `flat` one-hots or a structured `grid`; `features_for`, `referent_distance`, `sample_batch`. |
| `SignalingEnv.from_config(cfg)` | Build from any object exposing the referent-space fields. |
| `topographic_similarity(mapping, env, channel)` | Spearman correlation of referent distance vs. message distance (compositionality); not-applicable off a structured grid or a single-symbol channel. |
| `convention_stability(eval_events, window)` | Mean agreement of the referent->message map over the last `window` evals (1.0 = frozen). |
| `transmission_fidelity(eval_events, turnover_step)` | Accuracy before vs. after a fresh receiver is introduced (does a convention outlive its founders?). |
| `convention_rows(mapping, guesses)` | Per-referent exchange rows, flagging collisions and misses. |
| `format_convention(mapping, guesses, *, step, accuracy)` | Render one convention snapshot as an aligned table. |
| `format_exchanges(exchanges)` | Render individual trials as back-and-forth lines. |

The metrics are deliberately threshold-free: they report *not-applicable* rather
than a spurious number when the setup can't support them (e.g. topographic
similarity on an unstructured `flat` space or a single-symbol channel).

## License & attribution

Apache-2.0. emcomkit was extracted from the
[Beetle-Box](https://github.com/beetle-box) research framework and remains
Apache-2.0; please retain the `NOTICE` file and attribute Beetle-Box as its
origin.
