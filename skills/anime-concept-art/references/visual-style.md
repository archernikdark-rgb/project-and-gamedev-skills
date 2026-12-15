# Visual-style interpretation

Interpret ordinary style words as controls for a small set of related visual properties. Do not route them to a fixed gallery of presets, ask the user to rate every property, or repeat a list of axes in the final prompt. Establish the requested intent, then adjust only what the user's wording changes. Use smooth intermediate combinations when the request mixes terms.

## Intent and defaults

When the user asks for a character concept, concept art, or gives no presentation intent, use the **concept default**:

- exploratory, hand-drawn anime linework with a visibly sketch-like character;
- relatively flat, simple volume and restrained lighting;
- minimal painterly surface texture;
- high design-detail clarity: resolve identity anchors, facial features, eyes, costume construction, and requested small details;
- simple light-gray background, no scene or decorative texture unless requested.

“Anime” alone uses this established default. “Anime concept” names the design purpose; it does not add a separate style or layout beyond the requested output.

When the user asks for an **artistic illustration**, shift the base toward more painterly marks and modeled volume, softer or selectively lost edges, and somewhat lower design-detail density than a concept sheet. A restrained watercolor-like or oil-like surface may be inferred from the surrounding style cues; do not force both media or add a setting. Keep lighting at the level requested: “dynamic” changes gesture and composition, not automatically the light. Explicit scene, key-art, or cinematic language may support a more atmospheric treatment.

The concept and illustration defaults are starting positions, not locked recipes. User modifiers can move one property while leaving the others near their current level.

## Translate the user's words

Read combinations compositionally. Do not treat the following as a closed vocabulary; use them as causal interpretations of familiar terms:

- **Sketch / rough / exploratory:** loosen and break the line, reveal selected construction marks, and reduce surface finish. Do not erase design-critical details or make the face and eyes unreadable.
- **Graphic / cel-shaded:** organize value into a few clear shadow planes with crisp boundaries. This changes shadow geometry and edge clarity; it does not by itself mean thicker outlines, more realism, or more painterliness.
- **Painterly / oil-painted:** increase visible marks, layered opaque strokes, edge variation, and volumetric transitions. Oil language supports richer, more worked paint; it does not automatically require photorealism or maximal detail.
- **Watercolor:** use translucent washes, pigment variation, and selected soft edges. Preserve enough local contrast and line definition in the face, eyes, hands, and construction-critical overlaps.
- **Semi-realistic:** make anatomy, facial planes, light, and materials more naturalistically modeled while preserving the intended anime/game design. It does not automatically add texture density or photographic detail.
- **Pastel:** soften and lighten palette relationships across the whole image, including skin, hair, and eyes; reduce harsh contrast without draining subject-defining colors. Keep eye design readable with clear iris color structure, fine lash/eyelid marks, and intentional catchlights. “Luminous” adds soft light transitions or restrained glow where useful; it does not mean more realism.
- **Detailed / highly detailed:** increase design-detail density in the named subject or region: seams, closures, ornament logic, iris structure, or material boundaries as applicable. Do not substitute global noise, pores, strands, or arbitrary texture for requested design detail.
- **Textured:** add texture to the named medium or surface only. Do not grain the background or texture every material by default.
- **Classical / classic:** resolve from nearby words. “Classical painting” suggests balanced composition and layered, controlled modeling; “classic anime” suggests established anime shape language and clean readable rendering. Do not infer a specific historical period or medium without cues.
- **Dramatic / illuminated / backlit:** adjust light direction, contrast, and edge light as requested. Keep the underlying concept/illustration intent and palette unless those are also changed.
- **Dynamic:** change pose, gesture, camera, and motion cues. Do not infer dramatic light, a background scene, or extra props solely from this word.

Terms can affect more than one property when that is their ordinary meaning, but state their effects in the prompt through visible rendering outcomes rather than abstract axis names. For example, “luminous pastel anime, finely worked eyes” should affect the skin and eye rendering as well as the general palette, while preserving the explicitly requested eye detail.

## Prompt assembly and precedence

Priority: explicit user instructions → reference-locked identity and construction → requested presentation / design purpose → interpreted style modifiers → concept or illustration default → optional finishing details.

Build a concise rendering description from the resulting combination. Mention only the properties that matter for this image. Do not let one modifier silently rewrite unrelated properties: “cel-shaded” does not mean bold outlines; “pastel” does not mean less detailed eyes; “oil-painted” does not mean realistic anatomy; “dynamic” does not mean cinematic lighting. When the source image is cropped and the requested frame reveals unseen areas, extend the design conservatively and distinguish the inferred construction from confirmed reference details.

Apply the selected rendering treatment consistently to the face and eyes, costume, hair, and background as appropriate. Preserve readable anatomy, silhouette, color separation, requested details, and material boundaries at every finish level. Style never authorizes extra objects, studies, labels, or scenery.
