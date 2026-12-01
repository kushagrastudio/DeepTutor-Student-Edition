# Project Origin and Attribution

## Upstream project

This repository is a customized derivative of **DeepTutor**, originally developed by the HKUDS project team and its community contributors.

- Upstream repository: <https://github.com/HKUDS/DeepTutor>
- Upstream project documentation: <https://deeptutor.info/>
- Included upstream version: `1.7.4` (as identified by `deeptutor/__version__.py` in the supplied source archive)
- Main license: Apache License 2.0; see [`LICENSE`](LICENSE)

The upstream application, architecture, existing source files, documentation, assets, and contributor work remain attributable to their respective original authors. Existing upstream license notices, citation metadata, and third-party notices are retained in this repository. This derivative does not claim authorship of the original DeepTutor codebase or research paper.

## Additions in this edition

The following items were added for this student-focused edition:

- `deeptutor/skills/builtin/engineering-study-coach/` — an original built-in skill for step-by-step engineering and computer-science tutoring, worked examples, active recall, and source-aware revision.
- `tests/services/skill/test_student_study_coach_skill.py` — a focused test that checks the skill is discoverable and its instructions are readable through the existing skill service.
- A student-edition introduction and feature notes in [`README.md`](README.md).

The additional skill and documentation are authored for this derivative by **Kushagra Nigam**. The rest of the repository remains subject to the licenses and notices that accompanied the upstream source and bundled dependencies.

## Research citation

The original project's citation metadata is preserved in [`CITATION.cff`](CITATION.cff). Cite the original DeepTutor paper and authors when discussing or using the underlying research; do not attribute that paper to this derivative's maintainer.
