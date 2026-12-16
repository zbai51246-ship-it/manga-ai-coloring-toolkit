# Test Record: Single-Panel Colorization Pilot

- **Test date:** 2026-12-16
- **Workflow area:** ChatGPT Images single-panel manga colorization
- **Source:** User-supplied black-and-white crop of one complete manga panel
- **Color reference:** Earlier user-supplied flat-color page reference
- **Permission:** User confirmed authorization to use the page for this editing test.
- **Client:** ChatGPT web conversation
- **Model/version label:** Not shown in the user-facing interface
- **Generation attempts:** 1
- **Prompt status:** A short natural-language brief was used; this was **not** an exact controlled execution of `prompts/chatgpt-images-manga-recolor.md`.
- **Text in source crop:** No dialogue or speech bubbles; a paper/document prop contains small marks.
- **Local selection edit:** Not performed
- **Public redistribution permission:** Not established; source and output images are not stored in this public repository.

## Purpose

Test a single cropped panel as a smaller evaluation unit after full-page attempts. Assess approximate palette transfer, overall composition, and whether the original line drawing remains intact.

## Procedure

1. The user supplied a cropped black-and-white manga panel.
2. The previously supplied flat-color reference was used as palette context.
3. One generation request asked for anime-style colorization with the same overall scene and warm interior palette.
4. The output was visually compared with the supplied crop and the earlier reference.
5. No pixel-difference analysis, exact color sampling, repeated-run test, or local selection edit was performed.

## Observations

| Category | Result | Notes |
|---|---|---|
| Main palette | Partial / positive | Blonde hair, gray clothing, dark navy fabric, purple clothing, blue seat, and warm interior tones broadly followed the earlier reference. Exact color values were not measured. |
| Overall scene | Partial | The foreground seated character and background character remained recognizable in a similar arrangement. |
| Composition and crop | Partial | The broad low-angle framing and major scene elements were retained, but details and proportions were reinterpreted. |
| Original line art | Fail for pixel-level preservation | The output redrew contours, folds, and local drawing details instead of retaining the original ink pixels unchanged. |
| Clothing and material rendering | Visually strong | The result added smooth gradients, cel shadows, and highlights, but these also changed some local surface shapes. |
| Background | Partial | The warm room and blue seating palette were followed, but background details were simplified or re-rendered. |
| Text preservation | Not applicable / not tested | The supplied crop contained no dialogue or speech bubbles. Marks on the paper prop were not checked as text. |
| Character consistency across panels | Not tested | Only one panel was generated. |
| Repeatability | Not tested | Only one generation was performed. |

## Conclusion

**Useful as a colored visual draft; not suitable as evidence of original-line-art preservation.**

The single-panel test shows that a smaller crop can produce a coherent colorized image with a palette broadly aligned to the supplied reference. However, the model still re-rendered the linework and local structure. A single-panel crop did not, by itself, solve the preservation problem.

Because the prompt was a short natural-language brief rather than the exact repository prompt, this test does not validate the strict prompt template.

## Next experiment

The next useful experiment should separate color generation from ink preservation:

1. Keep the original line-art image as an untouched top layer.
2. Generate or prepare color information on a separate layer.
3. Align the color layer to the original drawing.
4. Composite the untouched line art above the color layer.
5. Inspect edge halos, color spill, and misalignment.

This is a proposed image-editing/compositing experiment, not a completed or verified feature of ChatGPT.

## Privacy and rights

The source and generated image were supplied or created in this conversation. They are not included in the public repository because public redistribution permission has not been established. This text-only record documents observations without publishing the artwork.
