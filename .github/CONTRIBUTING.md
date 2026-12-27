# Contributing

This repository holds the documentation and the open tools that run beside the ArkenAlpha EA. The tools, tests and
docs are MIT licensed (see [LICENSE](../LICENSE)) and pull requests to them are welcome. The EA source is not public;
report EA bugs and ideas as [issues](https://github.com/hawtrey/ArkenAlpha/issues/new/choose).

## Ground rules
- **English everywhere**: code, comments, logs, documentation and commit messages.
- **Tools never trade.** They read the EA's logs and local files and must not change trading behaviour.
- **Standard library only** for the tools, unless a pull request explains why a dependency is worth it.
- **No account data.** Never commit logs, `gp_journal.sqlite`, `gp_status.json`, account numbers or unmasked screenshots.

## Workflow
1. Fork, then branch from `main`: `feat/...`, `fix/...`, `docs/...`.
2. Run `python -m unittest discover -s tests` and `ruff check .`. With pre-commit installed, `pre-commit run --all-files`
   also runs gitleaks and yamllint.
3. Add or update a test for any new behaviour in `tools/`.
4. Update [CHANGELOG.md](../CHANGELOG.md) under *Unreleased*.
5. Commit with `<type>: <description>` where type is feat, fix, refactor, docs, test, chore or perf.

## Code style
- Python 3.12, 4-space indentation, functions under about 50 lines, constants instead of magic numbers.
- Errors are handled explicitly; a tool that cannot read its input says so and exits non-zero.
