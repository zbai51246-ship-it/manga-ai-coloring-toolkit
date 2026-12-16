# ChatGPT Images — Known Limitations and Review Notes

**Last reviewed:** 2026-12-16  
**Status:** Product guidance summary; manga-specific behavior still requires direct testing.

This page records practical cautions for the ChatGPT image editing workflow. It does not claim to be a complete list of product limitations.

## Confirmed in OpenAI product guidance

The OpenAI Help Center explains that ChatGPT can edit an uploaded image or an image generated in ChatGPT. Editing can be requested in natural language, with or without selecting a region.

The Help Center also notes that:
- the editor supports selecting part of an image and describing the edit;
- selection highlights are not always precise;
- an edit may extend beyond the highlighted region;
- available controls and the interface can differ between web and mobile.

Source: [OpenAI Help Center — Images in ChatGPT](https://help.openai.com/en/articles/11084440-images-in-chatgpt).

## Manga-specific risks to test

The following are review risks, not claims that every generation will exhibit them:

- small dialogue, captions, and sound effects may be altered;
- thin ink lines may be softened, shifted, or recolored;
- panel borders may change or become uneven;
- face details, costume ornaments, or hand anatomy may drift;
- colors may vary between panels even when a reference is supplied;
- a local edit may affect nearby regions;
- repeated edit rounds may introduce changes beyond the requested correction.

Record what actually happens in a test log. Do not describe a risk as a confirmed failure without evidence from an observed output.

## Practical safeguards

1. Keep an untouched copy of the original artwork.
2. Start with a single-panel pilot.
3. Use a flat-color reference with clearly defined roles.
4. Change one issue per iteration.
5. Inspect outside the selected region after every local edit.
6. Compare all lettering and line art at full resolution.
7. Restore original text or ink layers manually when necessary.
8. Save accepted versions separately.

## Model and version naming

Do not guess the internal model name from the visual result. Record the product and mode labels visible in the ChatGPT interface, the test date, and the client used (web, desktop, iOS, or Android). If the interface does not show a model version, write **not shown**.

## What remains unverified in this repository

- full-page manga colorization fidelity;
- preservation rate for Chinese dialogue and sound effects;
- exact base-color matching from a flat-color reference;
- consistency across multiple pages of the same character;
- reliability of local corrections around speech bubbles and thin line art;
- differences between ChatGPT clients or account configurations.

These items should be updated only after repeatable tests with permission-cleared artwork.


## Initial two-reference page test — 2026-12-16

A single ChatGPT image-generation attempt was made using a user-supplied black-and-white manga page and its flat-color reference. The generated output generally followed the reference palette and retained the overall page arrangement.

Preliminary visual observations:

- The main scene colors broadly followed the reference palette.
- The broad panel arrangement and major character poses remained recognizable.
- The output re-rendered some linework and local drawing details; this is not pixel-level preservation.
- Dialogue appeared broadly legible at normal viewing size, but small Chinese lettering and sound effects have not been verified character by character.
- Rendering was more gradient-rich and dimensional than the flatter color reference.
- Exact base-color values and out-of-selection behavior were not measured in this test.

Conclusion: **usable draft for review; not accepted as a preservation pass.** The test used one generation only, with no repeated-run comparison. The source and generated images are not included in this public repository because public redistribution permission has not been established.

See the full text-only record in `tests/chatgpt-images/2026-12-16-two-reference-page-recolor.md`.


## Line-art preservation exploration — 2026-12-16

A second exploration used the same user-supplied black-and-white page and an earlier flat-color reference. The user confirmed authorization for this editing test. Two separate full-page generation attempts were produced using similar high-level natural-language briefs.

Observed results:

- Both outputs retained the broad panel sequence and a palette broadly similar to the reference.
- Both outputs introduced richer gradients, highlights, and dimensional shading.
- Both outputs regenerated linework and local drawing details. They therefore do not satisfy a strict pixel-preservation requirement.
- Some local facial, costume, and contour details differed between the source and generated results.
- Most dialogue looked readable at normal viewing size, but exact glyph preservation was not verified.
- The two outputs were similar in broad appearance but not identical in local details.
- No selection-based local edit, exact color sampling, or pixel-difference measurement was performed.

**Conclusion:** useful colored reinterpretations, not preservation-grade recolors. This was an exploratory exercise using short natural-language briefs, not a controlled run of the full strict prompt template.

See `tests/chatgpt-images/2026-12-16-line-art-preservation-exploration.md`.


## Single-panel colorization pilot — 2026-12-16

A cropped single manga panel was supplied with the earlier flat-color page reference. One exploratory generation was made using a short natural-language brief, not the exact repository prompt template.

Observed results:

- Blonde hair, gray clothing, dark navy fabric, purple clothing, blue seating, and warm interior tones broadly followed the earlier reference.
- The foreground seated character and background character remained recognizable in a similar arrangement.
- The output added smooth gradients, cel shadows, and highlights.
- The model re-rendered contours, clothing folds, and local structures rather than preserving the original ink pixels.
- The source crop contained no dialogue or speech bubbles, so text preservation was not tested.
- Only one generation was made; repeatability and exact color values were not measured.

**Conclusion:** useful as a colored visual draft, but not evidence of original-line-art preservation. The short brief used for this exploratory test does not validate the repository's strict prompt template.

See `tests/chatgpt-images/2026-12-16-single-panel-colorization-pilot.md`.
