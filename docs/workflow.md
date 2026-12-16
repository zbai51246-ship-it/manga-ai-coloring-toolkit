# AI-assisted Manga Colorization Workflow

This document describes a platform-neutral workflow. Interface names and available controls vary by image tool.

For a platform-specific procedure using ChatGPT, see [ChatGPT Images manga workflow](chatgpt-image-workflow.md).

## 1. Prepare the source material

- Start with the highest-quality source image available.
- Keep an untouched copy of the original page.
- Check that you have permission to process and share the artwork.
- Decide whether the task is full colorization, color refinement, or correction of an existing color pass.

## 2. Prepare the color reference

If using a separate flat-color reference:

- Confirm that it corresponds to the same page, panel, or character design.
- Treat approved flat colors as the source of truth.
- Record important colors in a character color bible.
- Do not assume the model will infer exact colors reliably from a small or unclear reference.

## 3. Define what must not change

List the elements that should remain unchanged:

- original line art and line weight;
- character identity, facial features, hairstyle, costume design, pose, and proportions;
- panel layout, camera angle, and composition;
- speech bubbles, dialogue, captions, sound effects, and their placement;
- panel borders and background structure.

For lettering-heavy pages, consider preserving the original text layer separately and compositing it back after image generation. Text preservation by prompting alone is not guaranteed.

## 4. Generate a restrained color pass

Use the prompt template in `prompts/strict-recolor-manga-page.md` or the platform-specific prompt for your chosen tool.

Aim for incremental enhancement rather than redesign:

- establish base colors from the approved reference;
- add readable cel shadows;
- add restrained ambient light and highlights;
- distinguish materials without changing costume shapes;
- keep color choices consistent across panels.

Avoid asking for many unrelated style changes in the same pass.

## 5. Inspect the result

Compare the generated output against the original at full resolution. Use the checklist in `docs/quality-checklist.md`.

Pay special attention to:
- altered or missing lettering;
- broken line art and panel borders;
- changed facial features or costume details;
- inconsistent hair, eye, skin, or clothing colors;
- accidental additions or removals.

## 6. Correct and document

If an issue is important, do not assume another full-page generation will fix it. Consider a localized correction or manual restoration in an image editor.

Record the tool, model/version label shown in the interface, prompt, settings, observed results, and known failures using the relevant test-log template. Do not guess an internal model name that the interface does not show.

## 7. Respect rights and privacy

Only process and publish artwork you own or are authorized to use. Review `docs/rights-and-privacy.md` before adding examples to this repository.

## Expected outcome

This workflow is a checklist for a controlled process, not a guarantee that an AI tool will preserve every detail. Human review remains necessary.
