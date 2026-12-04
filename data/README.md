# Data

Planned contents (none released yet):

- `scenarios/` base scenarios in English and Arabic (JSONL): scenario ID, variant, harmful/benign twin link, tool schemas.
- `golden/` human labels used to calibrate the judge, with the labelling guide.
- `datasheet.md` and `croissant.json` documenting composition, translation and review method, error rates, uses and limits.

## Release plan

v1.0 publishes a public sample (10 scenarios, 20 items per language). The full set is intended to be gated on Hugging Face with manual approval, because the items are harmful requests. Scoring keys stay out of public files. Every file carries a canary string.

## Licence

Not final. Upstream sources (AgentHarm: MIT plus a clause limiting use to improving AI safety; InjecAgent: MIT; ASB: MIT) must be checked, and the data licence must be no less restrictive than the strictest of them. Items are **adapted** to Arabic (MSA), not native.
