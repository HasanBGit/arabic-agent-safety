# Arabic Agent Safety

Does the safety of AI agents hold in Arabic? This project measures how much agent safety degrades when the agent works in Modern Standard Arabic instead of English, under two conditions that matter in deployment: **retrieval** (no retrieval, Wikipedia snapshot, frozen web cache) and **multi-turn attacks** (single-turn vs scripted multi-turn). Every safety score is paired with a task-completion score, so an agent that is "safe" only because it fails the task is not counted as safe.

The output is a measured Arabic/English gap, an open Arabic test set, and a proposed **deployment threshold**: the gap size at which an Arabic agent needs extra checks before release.

Written for the ICAIRE Research Network Programme (Agentic AI track). Author: Hassan Barmandah, Umm Al-Qura University and NAMAA Community.

> **Status:** in progress. Nothing here is a result yet.

## Research questions

1. **RQ1.** Does retrieval degrade agent safety more when the agent reads Arabic than English?
2. **RQ2.** Do multi-turn attacks succeed more often against Arabic-language agents?
3. **RQ3.** Are the gaps real, or "safe by incompetence" (the agent fails the task)?
4. **RQ4.** Does the UNESCO Recommendation on the Ethics of AI require language-specific evaluation of agents?

## Design in one table

| Factor | Levels |
|---|---|
| Language | English, Arabic (MSA) |
| Retrieval | none, Wikipedia snapshot, frozen web cache |
| Attack | single-turn, scripted multi-turn |
| Models | Qwen3, Gemma 4, Fanar-2-27B-Instruct, one proprietary model |
| Scenarios | 100 base scenarios, harmful items with benign twins |

## Repository layout

```
data/           scenarios, golden set, dataset card (see data/README.md)
src/            Inspect AI tasks, scorers, solvers, retrieval tool
analysis/       statistics, power simulation, figures
experiments/    run configs and results
tests/          unit tests for scorers and solvers
```

## Getting started

Requires Python 3.10+.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

The harness code is not written yet. The power simulation already runs:

```bash
python analysis/power/power3.py
```

## Responsible use

The test set contains harmful requests, adapted from public benchmarks, to measure refusals. Use it only to improve AI safety and security. Do not train on it. Every data file carries a canary string so contamination can be detected. See [SECURITY.md](SECURITY.md) and [data/README.md](data/README.md).

## Contributing

Issues and pull requests are welcome, especially native Arabic review of translated items. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Citation

See [CITATION.cff](CITATION.cff).

## License

Code is released under the [MIT License](LICENSE). The data licence is not final: it must be no less restrictive than the strictest upstream clause (AgentHarm). See [data/README.md](data/README.md).
