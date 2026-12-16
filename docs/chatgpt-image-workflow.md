# ChatGPT Images Manga Colorization Workflow

**Status:** Proposed workflow — awaiting validation with a real, permission-cleared manga page.

This guide focuses on using ChatGPT's image upload and editing experience to colorize existing manga artwork. ChatGPT's interface and available controls can change over time, so record the labels visible in your own session rather than assuming a particular model or control is always available.

Official product guidance: [Images in ChatGPT](https://help.openai.com/en/articles/11084440-images-in-chatgpt).

## Goal

Add professional anime-style color, cel shading, and controlled lighting to an existing manga page while preserving the source artwork as closely as possible.

The workflow is intentionally conservative. A prompt can describe preservation requirements, but it cannot guarantee pixel-perfect preservation of line art, lettering, panel borders, or anatomy.

## Materials

Prepare these before starting:

1. **Image 1 — original artwork:** a clean, high-resolution scan or export of the manga page or test panel.
2. **Image 2 — flat-color reference (optional but recommended):** an approved color pass for the same artwork or the same recurring characters.
3. **Character color notes:** approved base colors for skin, hair, eyes, costume, and accessories, if available.
4. **A backup:** keep the original image untouched outside the ChatGPT conversation.

Use only artwork you created or have permission to process and share. Do not upload private commissions or unreleased work to a public repository without authorization.

## Recommended test order

### Test A — single-panel pilot

Start with one representative panel rather than an entire page. Prefer a panel with a clear character, visible line art, and enough colored surfaces to evaluate the result.

Record the crop and source file. Do not use a panel crop as proof that a full page will behave the same way.

### Test B — two-reference colorization

Attach the source as Image 1 and the flat-color reference as Image 2. In the prompt, define each image's role explicitly:

- Image 1 controls composition, line art, character design, pose, text, and panel structure.
- Image 2 controls the established base palette only.
- If Image 2 is a character reference from another scene, use it for palette guidance only; do not copy its pose, costume details, or composition.

Use the prompt in `prompts/chatgpt-images-manga-recolor.md`.

### Test C — full-page attempt

Only after reviewing the pilot should you try the full page. Keep the same approved color reference and the same core preservation instructions. Compare every panel with the original.

For pages with dense dialogue or small sound effects, consider keeping the original lettering layer separate for manual restoration after colorization. Do not assume prompting alone will preserve every glyph.

### Test D — targeted correction

When a small area needs correction, describe one specific change at a time. If the ChatGPT editor offers a selection tool, use it to indicate the target area and explain what must remain unchanged outside it.

The official Help Center notes that edits may extend beyond the highlighted area. Treat selection as guidance, not as a pixel-precise mask. Inspect nearby panels and boundaries after every local edit.

## Step-by-step in ChatGPT

1. Open a ChatGPT conversation where image upload and editing are available.
2. Attach Image 1. Attach Image 2 as well if you have a flat-color reference.
3. State clearly that you want to edit the uploaded artwork, not create a redesigned page from scratch.
4. Paste the prompt from `prompts/chatgpt-images-manga-recolor.md`.
5. Generate one pilot result and save a copy before making revisions.
6. Review it using `docs/quality-checklist.md`.
7. For the next turn, request only one correction: for example, correct the approved hair color, soften a shadow, or restore a specific background color.
8. Save each accepted version separately. Keep the original and previous accepted version so you can compare or roll back.
9. Record the result in `templates/chatgpt-images-test-log.md`.

The exact button names, selection controls, aspect-ratio options, and available usage limits can vary by client, plan, workspace settings, and product rollout. Follow the controls actually shown in your account.

## Iteration rules

- Change one issue per turn. Avoid combining color correction, anatomy changes, camera changes, and style redesign in a single request.
- Re-attach or clearly refer to the original source when a revision starts drifting from the manga.
- Keep the approved flat-color reference available when correcting character colors.
- Describe both the requested change and the elements that must remain untouched.
- If a change repeatedly damages nearby line art or text, stop iterating on the whole page and use a local image editor or restore the original layer manually.
- Do not treat a visually pleasing output as a successful preservation test unless it has been compared with the source.

## Acceptance criteria

A result is a candidate for acceptance only after the reviewer has checked:

- panel layout and framing;
- faces, hairstyles, costumes, poses, and proportions;
- main line art and panel borders;
- every speech bubble, caption, dialogue line, and sound effect;
- base colors against the approved reference;
- color consistency across recurring characters;
- unintended additions, omissions, or color spill.

Use **Pass / Partial / Fail / Not checked** for each category. Explain any Partial or Fail result. Do not invent a numeric score or claim a benchmark based on one example.

## What this workflow does not claim

- It does not claim ChatGPT will preserve all original pixels.
- It does not claim exact HEX color reproduction from a visual reference.
- It does not claim that the same prompt works identically across every account or product version.
- It does not claim a full-page result from a single-panel pilot.
- It does not claim a workflow is tested until an actual test log with source, prompt, output, and observations is completed.

## Sources

- [OpenAI Help Center — Images in ChatGPT](https://help.openai.com/en/articles/11084440-images-in-chatgpt)
