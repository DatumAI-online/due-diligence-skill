# Contributing

Contributions that improve accuracy, portability, industry coverage, evidence quality, or safety are welcome.

## Before opening a pull request

1. Keep `SKILL.md` focused on the core workflow.
2. Put detailed industry guidance in `references/`.
3. Do not add unsupported benchmark numbers or valuation multiples.
4. Cite authoritative sources in examples when factual claims are included.
5. Do not include confidential acquisition materials.
6. Run:

```bash
python scripts/validate_skill.py
python scripts/package_skill.py
```

7. Commit the regenerated `dist/` files with your change. CI runs `python scripts/package_skill.py --check` and fails if they are stale.

## Suggested contribution types

- Additional industry modules
- Better diligence questions
- Improved score calibration
- More reliable benchmark-source guidance
- Cross-platform installation improvements
- Test prompts and failure cases
- Corrections to legal, regulatory, or technical language

By submitting a contribution, you agree that it may be distributed under the repository's MIT License.
