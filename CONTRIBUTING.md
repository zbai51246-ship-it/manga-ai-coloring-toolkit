# Contributing

Thanks for considering a contribution to Manga AI Coloring Toolkit.

This repository is an early-stage collection of workflows, prompts, checklists, and documentation. Useful contributions are specific, reproducible, and honest about limitations.

## Ways to contribute

- Improve clarity or translate documentation.
- Add a workflow that you have personally tried.
- Report prompt failures or common artifacts.
- Add a quality-control checklist for a specific image tool.
- Share a character color-bible example using original or properly licensed artwork.
- Suggest improvements through GitHub Issues.

## Before submitting

1. Explain the problem the change addresses.
2. State which image tool or model was used, including its version when known.
3. Separate observed results from expectations.
4. Do not claim a workflow was tested unless you actually tested it.
5. Do not upload copyrighted artwork, private commissions, customer files, or personal data without permission.
6. Keep examples respectful and suitable for a broad creative audience.

## ChatGPT Images test reports

For contributions about the ChatGPT workflow, use `templates/chatgpt-images-test-log.md`. Include the client (web, desktop, iOS, or Android), the exact product or mode label shown in the interface, the source-image type, the role of each reference image, and the number of edit rounds.

If the interface does not display an underlying model/version, write **not shown**. Do not infer the internal model name.

When testing local edits, record whether the result changed pixels outside the selected area. Inspect nearby line art, panel borders, and lettering even when they were not selected.

## Suggested test report

When reporting a workflow result, include:

- Tool/model and version (if available)
- Input type (original line art, flat-color reference, or both)
- Prompt or settings that materially affect the result
- What worked
- What failed or changed unexpectedly
- Whether text, line art, panel borders, and character colors were checked

Do not include private account details, API keys, passwords, or access tokens.

## Pull request checklist

- [ ] The change has a clear purpose.
- [ ] Any claimed test was actually performed.
- [ ] Copyright and permission have been checked.
- [ ] Links work and terminology is consistent.
- [ ] Limitations are documented where relevant.
