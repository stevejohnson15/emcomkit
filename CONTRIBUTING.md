<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright (c) 2026 emcomkit contributors -->

# Contributing to emcomkit

Thanks for your interest! emcomkit is deliberately small and dependency-light;
contributions should keep it that way.

## Development setup

```bash
uv sync --extra dev
uv run pytest --cov
uv run ruff check
```

## Standards

- **Apache-2.0** with an SPDX header on every source file:
  ```python
  # SPDX-License-Identifier: Apache-2.0
  # Copyright (c) 2026 emcomkit contributors
  ```
- **Tests + coverage.** The suite must pass and coverage stays at or above the
  `fail_under` gate (90%). New behavior needs new tests.
- **Lint clean.** `ruff check` must pass (line length 100; rules `E,F,I,W,UP,B`).
- **Keep the dependency surface minimal.** NumPy and SciPy are the only hard
  dependencies. Please do not add heavy dependencies to the core.
- **No natural language in the channel.** The invented-symbol channel is a
  clean-room guarantee; keep referent and message representations free of
  natural-language content.
- **Public API is stable.** Changes to existing signatures should be additive and
  backward compatible where possible.

## Provenance

emcomkit was extracted from [Beetle-Box](https://github.com/beetle-box). Keep the
`NOTICE` attribution intact.
