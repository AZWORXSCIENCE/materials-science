![AZWORX SCIENCE — materials-science repository header](https://raw.githubusercontent.com/AZWORXSCIENCE/.github/8484d5889581d0a60b0e62708364656e65051f30/branding/repositories/materials-science/header.svg)

# materials-science
Ilmu material

**Draft-active · Applied & Advanced Sciences** — Material properties and conceptual models. Core [1.2.0](https://github.com/AZWORXSCIENCE/core/tree/538f9dc36969837593076d0c4921b22f181a10e8) pinned. Founder provided Gemini research; ChatGPT performed engineering integration. All content is an educational draft, L0 / NOASSERTION. No scientific certification, release, blanket license grant or hazardous real-world procedures. Human scientific and rights reviews remain pending.

## Mission 08 — six concept packages

- [crystal structures](concepts/crystal-structures/theory.md) · `materials-science.fundamentals.crystal-structures` · [Bahasa Indonesia](concepts/crystal-structures/learn.id.md)
- [material classification](concepts/material-classification/theory.md) · `materials-science.fundamentals.material-classification` · [Bahasa Indonesia](concepts/material-classification/learn.id.md)
- [elasticity](concepts/elasticity/theory.md) · `materials-science.fundamentals.elasticity` · [Bahasa Indonesia](concepts/elasticity/learn.id.md)
- [thermal properties](concepts/thermal-properties/theory.md) · `materials-science.fundamentals.thermal-properties` · [Bahasa Indonesia](concepts/thermal-properties/learn.id.md)
- [electrical properties](concepts/electrical-properties/theory.md) · `materials-science.fundamentals.electrical-properties` · [Bahasa Indonesia](concepts/electrical-properties/learn.id.md)
- [material selection](concepts/material-selection/theory.md) · `materials-science.fundamentals.material-selection` · [Bahasa Indonesia](concepts/material-selection/learn.id.md)

## Reproduce engineering checks

With Core checked out at the pinned revision:

```sh
python path/to/core/validator.py concepts/*/concept.json
python -I -B tests/run_cases.py .
```

[Mission plan](MISSION_08_PLAN.md) · [Research summary](RESEARCH_SUMMARY.md) · [Integration evidence](evidence/mission-08-integration.json) · [Source registry](SOURCE_REGISTRY.json) · [Contributing](CONTRIBUTING.md) · [Agent instructions](AGENTS.md).

[Organization registry](https://github.com/AZWORXSCIENCE/science/blob/main/registry/repositories.json) · [Governance V2.1](https://github.com/AZWORXSCIENCE/science/blob/main/decisions/0002-governance-v2.1.md) · [Multi-license policy](https://github.com/AZWORXSCIENCE/science/blob/main/LICENSING.md). Existing Atlas branding preserved.
