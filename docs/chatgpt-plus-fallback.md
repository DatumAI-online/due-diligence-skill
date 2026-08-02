# ChatGPT Plus fallback

Native Personal Skills are not generally available on ChatGPT Plus. Plus users can still use this workflow through a custom GPT or a Project.

## Option A: Custom GPT

1. Extract `dist/business-acquisition-due-diligence.zip`.
2. In ChatGPT, open **GPTs → Create**.
3. Name the GPT **Business Acquisition Due Diligence**.
4. Copy the contents of `business-acquisition-due-diligence/SKILL.md` into the GPT instructions.
5. Upload the files from `business-acquisition-due-diligence/references/` as knowledge files.
6. Enable Web Search and Data Analysis when available.
7. Add a conversation starter such as: `Evaluate a business I am considering acquiring.`
8. Save the GPT privately, share it by link, or publish it subject to ChatGPT policies and workspace settings.

## Option B: ChatGPT Project

1. Create a new Project named **Business Acquisition Due Diligence**.
2. Extract the installable ZIP and upload `SKILL.md` plus the seven files in `references/`.
3. Add this Project instruction:

```text
Follow SKILL.md as the controlling workflow for every business-acquisition analysis in this Project. Read only the relevant reference files, use current web research for changing facts and benchmarks, distinguish verified facts from seller claims, and end with a confidence level and assumption percentage.
```

4. Start a project chat with: `What business am I considering acquiring?`

## Limitations

A custom GPT or Project is a practical fallback, not the same as a natively installed Skill. Automatic triggering, sharing controls, administration, and product behavior may differ.
