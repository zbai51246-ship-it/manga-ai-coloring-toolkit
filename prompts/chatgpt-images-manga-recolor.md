# ChatGPT Images — Strict Manga Recolor Prompt

**Purpose:** Edit an uploaded manga page or panel for colorization. This is a starting prompt, not a guarantee of exact preservation.

## Reference roles

Attach the images in this order and identify them in your message:

- **Image 1:** original black-and-white manga artwork. This is the authority for line art, composition, character identity, poses, anatomy, panel layout, backgrounds, lettering, and all visual structure.
- **Image 2:** approved flat-color reference. This is the authority for established base colors only. Do not copy its composition or pose unless it is also the same original artwork.

If you have only one image, remove the Image 2 instructions and ask for a restrained colorization that does not invent definitive character colors where the source is ambiguous.

## Main English prompt

```text
Edit Image 1 — do not create a new manga page from scratch.

Use Image 1 as the original manga artwork. Use Image 2 only as the approved flat-color reference.

COLORIZATION ONLY. This is not an artwork redesign.

Preserve Image 1 as closely as possible:
- Keep the original panel layout, panel borders, framing, camera angle, composition, and background structure.
- Keep the original character identities, facial features, expressions, hairstyles, costume designs, accessories, poses, anatomy, and proportions.
- Preserve the original ink lines and line weight. Do not redraw, simplify, erase, or replace the line art.
- Keep every speech bubble, caption, dialogue line, sound effect, and other written mark in its original position. Do not rewrite, translate, paraphrase, invent, remove, or rearrange any text.
- Do not add or remove objects, decorations, costume details, or background elements.

Use the established flat colors in Image 2 as the base-color reference. Do not randomly change the skin, hair, eye, clothing, or accessory palette. If a color is unclear, keep it restrained and do not invent a new character design.

Only add professional Japanese anime-style color rendering to the existing artwork: clean base-color boundaries, readable cel shadows, restrained ambient light, subtle gradients, and controlled material-aware highlights. Keep shadows and highlights subordinate to the original drawing.

The final image should read as the same original manga artwork with color added — not as a redraw, reinterpretation, or new illustration.

If a requested color treatment conflicts with preserving the original artwork, prioritize preserving the original artwork.
```

## Targeted correction prompt

Use this for one small correction after reviewing a first result. Replace the bracketed text with one specific change.

```text
Make only this correction: [describe one specific color or shading change].

Keep the rest of the current image unchanged, especially the original line art, face, pose, proportions, costume design, panel layout, speech bubbles, lettering, and background.

Do not make any other improvements or stylistic changes. If the correction cannot be made without changing nearby important details, leave those details as they are.
```

## Optional negative constraints

```text
No redraw, no redesign, no changed composition, no new camera angle,
no altered anatomy, no changed pose, no different facial features,
no new costume details, no missing line art, no changed panel borders,
no missing speech bubbles, no rewritten dialogue, no translated lettering,
no invented sound effects, no random palette changes, no added objects.
```

## Chinese usage notes

- 图 1 是绝对主体：线稿、人物、动作、构图、背景、文字均以它为准。
- 图 2 只负责提供已经确认的基础颜色，不负责提供构图或动作。
- 第一轮先测试单格，不要直接用整页结果判断提示词是否可靠。
- 后续每轮只要求修改一个明确问题。
- 如果文字、线稿或边框被改坏，优先考虑恢复原图对应图层，不要无限重复整页生成。

## Important

Prompt instructions are not a pixel lock. Inspect output at full resolution. Keep an untouched original and record both successful and unsuccessful results in the test log.
