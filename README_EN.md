# Research-Paper-Skill

[中文](README.md) · [Installation](docs/installation.md) · [Example](examples/manuscript.md) · [Usage](docs/usage.md) · [MIT](LICENSE)

Review a manuscript one claim at a time. This skill connects contributions to prior work, assumptions, derivations and experiments. Ask for a first assessment, a replacement section or a complete revision with a submission checklist. The module instructions are in Chinese. Request feedback in English or another language and keep the manuscript in its original language.

## Try it

Copy the [skill folder](research-paper-skill/) into `.agents/skills/` in your project. Open a compatible client and attach the [fictional manuscript](examples/manuscript.md).

```text
Use $research-paper-skill to audit this draft. Map each claim to its evidence.
Leave the text and figures unchanged. Rank any problems by their effect on the conclusion.
```

For a focused edit, specify what may change and what must stay fixed.

```text
Use $research-paper-skill to rewrite only the abstract and results in English.
Keep table order and labels. Report absolute changes in percentage points.
Return replacement LaTeX and list unverified facts separately.
```

## An example of the distinction the skill checks

In a simulated factorial comparison, the baseline scores 72%, A scores 73%, B scores 74% and the combined method scores 78%. The combined gain is **6 percentage points**. The gain from adding A changes from 1 point to 4 points when B is present. The interaction is **3 points**. See the [worked revision](examples/walkthrough.md).

## Pick a module

| Task | Modules |
|---|---|
| Establish scope and evidence | [01 Journal guidelines](research-paper-skill/references/01-journal.md) · [02 Novelty and evidence](research-paper-skill/references/02-logic.md) |
| Write the paper | [03 Abstract](research-paper-skill/references/03-abstract.md) · [04 Introduction](research-paper-skill/references/04-introduction.md) · [05 Related work](research-paper-skill/references/05-related.md) |
| Check the argument | [06 Methods and proofs](research-paper-skill/references/06-method.md) · [07 Experiments](research-paper-skill/references/07-experiments.md) · [08 Conclusion](research-paper-skill/references/08-conclusion.md) |
| Prepare for submission | [09 Layout and figures](research-paper-skill/references/09-layout.md) · [10 Language](research-paper-skill/references/10-language.md) · [11 Final review](research-paper-skill/references/11-review.md) · [12 Rebuttal](research-paper-skill/references/12-rebuttal.md) |

The optional [arithmetic helper](research-paper-skill/scripts/check_numbers.py) uses the Python standard library. File conversion, web access, compilation and visual inspection depend on the host. The skill asks before editing figures and flags checks it could not perform. Authors retain responsibility for verifying citations, results and final submission.

Use synthetic material for public examples. Keep confidential manuscripts and reviewer correspondence out of public issues and pull requests. See [Contributing](CONTRIBUTING.md) and the [changelog](CHANGELOG.md).
