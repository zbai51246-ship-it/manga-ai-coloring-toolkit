# Test Record: Two-reference Manga Page Recolor

- **Test date:** 2026-12-16
- **Workflow:** ChatGPT Images two-reference manga colorization
- **Prompt:** `prompts/chatgpt-images-manga-recolor.md`
- **Client:** ChatGPT web conversation
- **Model/version label:** Not shown in the user-facing interface
- **Run count:** 1 generation
- **Source:** User-provided black-and-white manga page
- **Color reference:** User-provided flat-color version of the same page
- **Source dimensions / output dimensions:** Not measured in this record
- **Public redistribution permission:** Not established; source and output images are intentionally not included in this public repository

## Purpose

Check whether the two-reference prompt can produce a colorized draft whose palette follows the supplied flat-color guide while retaining the page's broad composition, character designs, panel structure, and lettering.

## Procedure

1. The black-and-white page was supplied as Image 1.
2. The matching flat-color page was supplied as Image 2.
3. A single image-generation request asked for anime-style colorization, cel shading, lighting, and preservation of original panel layout and Chinese lettering.
4. The generated output was visually compared with both supplied images in the conversation.
5. No second revision or localized selection edit was run.

## Preliminary observations

| Category | Result | Notes |
|---|---|---|
| Overall panel arrangement | Partial | The major page structure and panel sequence remained recognizable. |
| Camera/composition | Partial | Broad framing was retained, but some internal drawing details were re-rendered. |
| Character identity | Partial | Main characters remained recognizable; this is not proof of exact feature preservation. |
| Hair and costume palette | Partial / positive | Main blonde, gray, navy, purple, orange, and yellow palette choices broadly followed the reference. |
| Background palette | Partial / positive | Warm architecture, red structure, and green foliage broadly followed the reference; exact color values were not measured. |
| Cel shading and lighting | Positive visual result | The output added stronger gradients, highlights, and dimensional shading than the flatter reference. |
| Original line art | Partial / not preserved pixel-for-pixel | Some linework and local details were regenerated rather than kept as untouched source pixels. |
| Chinese dialogue | Inconclusive | Most dialogue appeared legible at normal viewing size, but individual glyphs were not verified character by character. |
| Sound effects / small lettering | Not checked fully | Requires zoomed, character-by-character comparison with the original. |
| Exact color match | Not measured | Visual palette alignment was observed; no pixel sampling or color-difference metric was performed. |
| Repeated-run consistency | Not tested | Only one generation was performed. |
| Local selection spill | Not tested | No selection-based edit was used. |

## Outcome

**Usable draft for visual review; not accepted as a final preservation pass.**

The result demonstrates that this prompt can produce a colored draft whose major palette choices resemble the supplied reference. It does not establish pixel-level line-art preservation, exact text preservation, exact color matching, or repeatability.

## Follow-up tests

1. Zoom in and compare all dialogue, captions, sound effects, and small text against the source.
2. Compare important facial features, costume contours, and panel borders at full resolution.
3. Run a separate single-panel pilot to reduce the number of visual elements being evaluated at once.
4. Run one targeted correction and inspect whether the edit affects surrounding linework.
5. Repeat the same test prompt on a permission-cleared test page and compare outputs before making any repeatability claim.

## Privacy and rights note

The original and generated images were supplied for this conversation. They are not committed to this public repository. Add image examples only after confirming that the repository owner has the right to publish them.
