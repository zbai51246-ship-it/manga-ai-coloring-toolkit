# Strict Manga Recolor Prompt Template

Use this as a starting point and adapt it to the capabilities of your image tool. Prompt adherence is not guaranteed.

## Two-reference workflow

- **Image 1:** original black-and-white manga artwork.
- **Image 2:** approved flat-color reference for the same artwork or characters.

## English prompt

```text
Use Image 1 as the original manga artwork and Image 2 as the approved flat-color reference.

COLORIZATION ONLY — NOT an artwork redesign.

Preserve the original artwork as closely as the tool allows:
- Keep the original line art, panel layout, composition, camera angle, poses, anatomy, proportions, and character designs.
- Do not alter facial features, hairstyles, costumes, accessories, backgrounds, or panel borders.
- Keep all speech bubbles, dialogue, captions, sound effects, and text in their original positions. Do not rewrite, translate, invent, or rearrange lettering.
- Treat the established flat colors in Image 2 as the color reference. Do not randomly reinterpret the character palette.

Only enhance the existing colors with controlled Japanese anime-style cel shading, clear shadow shapes, restrained ambient lighting, subtle gradients, and material-aware highlights.

Maintain consistent character colors across all panels. Keep color boundaries clean and respect the original ink lines. Avoid adding or removing objects or decorative details.

If a detail is unclear, preserve the source rather than inventing a new design.
```

## Suggested negative constraints

```text
No redesign, no new costume details, no altered face, no changed hairstyle,
no pose changes, no anatomy changes, no panel rearrangement, no cropped panels,
no missing speech bubbles, no rewritten text, no translated text,
no invented sound effects, no random palette changes, no added objects.
```

## 中文说明

- 图 1 是原始黑白漫画。
- 图 2 是已经确认的平涂参考。
- 目标是上色和光影增强，不是重新设计画面。
- 重点检查人物设计、线稿、分镜、对白气泡和拟声词是否被改变。

## Important

Image models may still modify text, line art, or small details. For comic pages with important lettering, inspect the result carefully and consider restoring the original text layer manually. Keep the original file so changes can be compared and reversed.
