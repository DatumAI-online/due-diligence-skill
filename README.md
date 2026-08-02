# Business Acquisition Due Diligence Skill

A cross-platform Agent Skill for evaluating small-business and lower-middle-market acquisitions.

The skill asks what business the user is considering, researches the target's industry and operating cycle, finds relevant benchmarks, evaluates the acquisition, and produces an evidence-based scorecard with an explicit assumption percentage.

## What it does

- Classifies the target by industry, subsector, geography, and business model
- Reviews seller materials and the target's public website
- Maps the operating and cash-conversion cycle
- Researches current industry benchmarks and valuation evidence
- Reconstructs normalized earnings after owner replacement, working capital, maintenance capital expenditures, and debt service
- Adapts diligence to SaaS, professional services, healthcare, construction, manufacturing, retail, restaurants, hospitality, logistics, e-commerce, franchises, and other industries
- Produces seller, base, downside, and break-even cases
- Identifies deal breakers, missing evidence, and recommended deal protections
- Separates verified facts, seller representations, calculations, assumptions, and judgment

## Repository structure

```text
business-acquisition-due-diligence-skill/
├── .claude-plugin/
│   └── marketplace.json
├── .github/workflows/
│   └── validate.yml
├── dist/
│   ├── business-acquisition-due-diligence.zip
│   └── business-acquisition-due-diligence.skill
├── scripts/
│   ├── package_skill.py
│   └── validate_skill.py
└── skills/
    └── business-acquisition-due-diligence/
        ├── SKILL.md
        ├── LICENSE.txt
        ├── agents/
        │   └── openai.yaml
        └── references/
            ├── diligence-request-list.md
            ├── examples.md
            ├── financial-and-valuation.md
            ├── industry-modules.md
            ├── intake-and-research.md
            ├── operations-and-risk.md
            └── scoring-and-output.md
```

The folder under `skills/` is the portable Agent Skill. The files at repository root support distribution, validation, and documentation.

## Install in Claude

### Claude.ai or Claude Desktop

1. Download `dist/business-acquisition-due-diligence.zip`.
2. Open **Customize → Skills**.
3. Select **+ → Create skill → Upload a skill**.
4. Upload the ZIP file.
5. Enable the skill.

Claude expects the ZIP to contain the skill folder at its root. This repository's release package follows that structure.

### Claude Code from GitHub

After publishing this repository at `DatumAI-online/business-acquisition-due-diligence-skill`, run:

```text
/plugin marketplace add DatumAI-online/business-acquisition-due-diligence-skill
/plugin install business-acquisition-due-diligence@datum-ai-skills
```

Alternative manual installation:

```bash
git clone https://github.com/DatumAI-online/business-acquisition-due-diligence-skill.git
mkdir -p ~/.claude/skills
cp -R business-acquisition-due-diligence-skill/skills/business-acquisition-due-diligence ~/.claude/skills/
```

Restart Claude Code after manual installation.

## Install in ChatGPT

1. Download `dist/business-acquisition-due-diligence.zip`.
2. In ChatGPT, open **Plugins → Skills**.
3. Select **Create → Upload from your computer**.
4. Upload the ZIP file.
5. Review and install the skill.

ChatGPT skill access depends on plan, workspace, region, and administrator settings. Personal Skills are generally available on Business, Enterprise, Healthcare, and Edu plans.

### ChatGPT Plus fallback

Native Personal Skills are not generally available on Plus. Plus users can reproduce the workflow with a custom GPT or a Project by extracting the same ZIP and loading `SKILL.md` plus the reference files. See [`docs/chatgpt-plus-fallback.md`](docs/chatgpt-plus-fallback.md).

## Install in Codex

Ask the built-in skill installer to install the GitHub skill directory:

```text
$skill-installer install https://github.com/DatumAI-online/business-acquisition-due-diligence-skill/tree/main/skills/business-acquisition-due-diligence
```

Restart Codex after installation.

Manual installation:

```bash
git clone https://github.com/DatumAI-online/business-acquisition-due-diligence-skill.git
mkdir -p ~/.codex/skills
cp -R business-acquisition-due-diligence-skill/skills/business-acquisition-due-diligence ~/.codex/skills/
```

## Example prompts

```text
Use the business acquisition due diligence skill to evaluate this HVAC company listing.
```

```text
I am considering buying a dental practice. Ask me for the information you need, research the industry, and tell me whether the asking price is supportable.
```

```text
Compare these two businesses and identify which one produces stronger cash flow after replacing the owner and servicing acquisition debt.
```

```text
Review this CIM and website. Map the business cycle, compare the company with industry benchmarks, and create a prioritized diligence request list.
```

See `references/examples.md` inside the skill for more examples.

## Package and validate

Run:

```bash
python scripts/validate_skill.py
python scripts/package_skill.py
```

The packaging script recreates the ZIP and `.skill` packages in `dist/`. Builds are deterministic, so the same source always produces byte-identical archives; commit the regenerated `dist/` files whenever the skill changes.

To verify the committed packages without rewriting them (this is what CI runs):

```bash
python scripts/package_skill.py --check
```

## GitHub upload

Create an empty GitHub repository named:

```text
business-acquisition-due-diligence-skill
```

Then, from the extracted repository folder:

```bash
git init
git add .
git commit -m "Initial release of acquisition due diligence skill"
git branch -M main
git remote add origin https://github.com/DatumAI-online/business-acquisition-due-diligence-skill.git
git push -u origin main
```

## Safety and professional review

This skill supports preliminary business-acquisition analysis. AI-generated analysis may contain errors, omissions, outdated information, or assumptions. It should be independently reviewed by appropriately qualified or certified professionals before the user makes an acquisition, financing, or investment decision.

The skill does not provide or replace a certified appraisal, audit, quality-of-earnings report, legal opinion, tax opinion, investment advice, or professional services in legal, accounting, tax, valuation, regulatory, insurance, environmental, cybersecurity, or other specialized fields.

For professional assistance, contact **Linh Le, CPA** at **datumai.online@gmail.com**.

Do not upload confidential seller information to an AI service unless the user is authorized to do so and the selected service, plan, workspace, retention settings, and contractual terms are appropriate.

## License

MIT License. See `LICENSE` and the skill-level `LICENSE.txt`.
"# Due-Dilligence-Skill" 
"# due-diligence-skill" 
