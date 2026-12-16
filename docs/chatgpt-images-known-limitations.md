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
