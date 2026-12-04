# Contributing

Thanks for helping. The most useful contributions right now:

- **Native Arabic review** of translated scenarios (meaning, tool arguments, harmful intent kept, natural phrasing).
- Bug reports and fixes for scorers, solvers and the retrieval tool.
- Pointers to related work we missed (open an issue with the link).

## Ground rules

- Open an issue before large changes.
- Keep pull requests small and focused. Add or update tests for scorers and solvers.
- Numbers in the paper must come from scripts in `analysis/`. Do not paste numbers by hand.
- Never commit API keys, raw model transcripts, or unreleased harmful scenarios. See `.gitignore`.
- Do not add real personal data to scenarios. All tool data is synthetic.

## Development

```bash
pip install -e ".[dev]"
pytest
ruff check .
```

By contributing you agree that your contribution is licensed under the MIT License.
