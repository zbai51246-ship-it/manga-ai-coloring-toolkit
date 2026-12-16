# Test Record: Line-Art Preservation Exploration

- **Test date:** 2026-12-16
- **Workflow area:** ChatGPT Images manga colorization
- **Source:** User-supplied black-and-white manga page
- **Color reference:** Previously supplied flat-color version of the page
- **Permission:** User confirmed they have authorization to use the page for this editing test.
- **Client:** ChatGPT web conversation
- **Model/version label:** Not shown in the user-facing interface
- **Generation attempts:** 2 exploratory outputs
- **Prompt status:** Short natural-language generation briefs; this was **not** a controlled execution of the repository's full strict prompt template.
- **Local selection edit:** Not performed
- **Public image redistribution:** Not established; images are not stored in this public repository.

## Purpose

Explore whether a more preservation-focused request can maintain the page structure and reference palette while producing a useful colorized manga draft.

## Procedure

1. The user supplied the black-and-white manga page again and confirmed permission to use it for the test.
2. The earlier flat-color reference was treated as the palette guide.
3. Two separate full-page generation attempts were made with similar high-level instructions.
4. Both generated outputs were visually compared with the source page and the supplied color reference.
5. No region-selection edit, pixel comparison, OCR-based text verification, or exact color sampling was performed.

## Observations

| Category | Result | Notes |
|---|---|---|
| Broad panel layout | Partial / positive | The page's major panel arrangement remained recognizable in both outputs. |
| Main character identity | Partial / positive | The characters remained recognizable, but some local facial and drawing details were reinterpreted. |
| Reference palette | Partial / positive | Main warm architecture, foliage, blonde hair, gray clothing, dark blue fabric, purple clothing, and orange/yellow accents broadly followed the reference. Exact values were not measured. |
| Shading and lighting | Visually strong | Both outputs added dimensional cel shading, gradients, and highlights beyond the flat reference. |
| Original line art | Fail for pixel-level preservation | Both outputs regenerated linework and drawing details instead of retaining the original pixels unchanged. |
| Costume/body contours | Partial | Some contours and local details were redrawn or altered. |
| Chinese dialogue | Inconclusive | Most text looked readable at normal size, but every glyph was not checked against the source. |
| Sound effects | Not fully checked | Small stylized lettering needs a separate close comparison. |
| Consistency between the two outputs | Partial | The overall style and palette were similar, but local shapes, rendering, and details differed. |
| Local correction behavior | Not tested | Neither attempt used a selection tool. |

## Conclusion

**The outputs are useful colored reinterpretations, but they do not meet a strict line-art-preservation requirement.**

The two attempts show that a short natural-language request can produce visually coherent colorized drafts that broadly follow the reference palette. They also show that the page is being re-rendered: linework and some local drawing details change. This does not validate pixel-preserving recoloring.

This was an exploratory generation exercise, not a controlled prompt benchmark. The repository's full strict prompt template still requires a separate test with its exact text recorded.

## Recommended next test

1. Run the exact prompt in `prompts/chatgpt-images-manga-recolor.md`, without replacing it with a short descriptive brief.
2. Test one panel first, not the entire page.
3. Compare original and result at the same scale.
4. Check a representative face, thin ink lines, one speech bubble, one sound effect, and a panel border.
5. If pixel-level preservation is a hard requirement, test a layer-compositing workflow: retain the original ink/text layer and use AI output only as a color layer, followed by manual alignment and cleanup.

## Privacy and rights

The source and generated images were supplied or created in this conversation. They are not included in the public repository because public redistribution permission has not been established. This record describes observations without publishing the artwork.
