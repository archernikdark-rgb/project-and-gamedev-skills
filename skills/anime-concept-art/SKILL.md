---
name: anime-concept-art
description: Create anime character concept artwork and design sheets from image references or text, interpreting the requested rendering direction from sketch and cel-shading through painterly and semi-realistic treatments. Use for characters, clothing, creatures, props, weapons, expressions, poses, turnarounds, A-poses, and detail sheets with precise framing and reference roles. Also use for generation prompts when explicitly requested.
---

# Anime Concept Art

Create a useful design document in the established concept-sketch style. Generate artwork when the user requests artwork; return only a ready-to-use prompt when explicitly requested. Respond in the user's language.

## Interpret the input

Accept references, text, or both. Extract:
- Subject: character, costume, creature, object, weapon, accessory, or other design.
- Operation: new design, exploration, faithful study, edit, or deliberate redesign.
- Scope: exact studies to include and exclude.
- Presentation: counts, variants, views, framing, pose, dynamic/static treatment, sheet versus separate images, dimensions, background, labels.
- Reference roles: identity/design, face, expression, pose, costume, materials, palette, visual style.

Treat explicit counts and “only / только” as hard constraints. User instructions override defaults and style conventions. Do not add bonus bodies, props, expressions, alternate costumes, detail callouts, chibi studies, or ornaments. Distinguish view count, variant count, and output image count.

Proceed without questions when sufficient information exists. Clarify only when an unavailable essential reference, missing subject, contradictory constraint, or ambiguous identity assignment prevents a correct result. Use reasonable defaults for nonessential omissions; briefly state consequential assumptions.

## Resolve references

Inspect all supplied images. View local images before using them when not already seen. Follow explicit roles exactly: “character from 3, expression from 1, pose from 2” preserves identity and clothing from 3 and transfers only expression and pose from the others. Never transfer costume, identity, ornaments, or body proportions from a style/pose reference without instruction.

Without explicit roles, preserve the clearly identified subject reference and use other references for compatible cues. Clarify competing subject identities instead of averaging them. Preserve facial structure, apparent age, proportions, hair, costume construction, accessories, material boundaries, and palette across studies. Change only requested dimensions. Infer unseen surfaces conservatively; do not claim invented construction is reference-confirmed. For exploration vary only requested design axes.

## Choose the scope

Read [sheet-types.md](references/sheet-types.md) for the selected mode. Combine modes only on request. Apply defaults only to unspecified fields:
- Generic new character concept: one full-body three-quarter study, relaxed static pose, flat light-gray background without texture; no extra panels.
- Expressions without a count: three head studies—neutral, pleased, concerned.
- Turnaround without named views: front, side, back. Four views: front, three-quarter, side, back. Respect explicit named views and sequence.
- A-pose: full body, feet grounded, arms gently angled down away from torso; same pose across views.
- Object: one readable three-quarter study; technical views only when requested.
- Layout: fit requested studies at readable size with generous space and no accidental cropping.

For combined sheets allocate space for every category. Apply framing per study: bust expressions and full-body poses can coexist without cropping all studies identically.

## Build and execute

Interpret style words compositionally using [visual-style.md](references/visual-style.md): default to concept art unless the user asks for an artistic illustration, then adjust only the visual properties their wording implies. Do not route phrases through fixed presets or ask the user to specify every property. Read [quality-control.md](references/quality-control.md) before prompting and apply its contour, color-separation, anatomy, object-inventory, and layout criteria without overriding the chosen rendering. Use the written positive criteria to calibrate style and view the bundled negative examples when diagnosing a quality failure; never use negative examples as visual generation references. Assemble task, reference roles, identity anchors, exact scope, layout, style, and exclusions using [prompt-template.md](references/prompt-template.md). Remove unused sections and contradictory defaults.

Use the available image-generation/editing tool for requested artwork; follow its current reference-attachment and transparency instructions. Include every relevant reference through the supported mechanism. If essential images cannot be attached, ask for them again. Do not substitute a new design for a faithful study. Do not ask for approval of an already specified generation prompt.

If the user requests only a prompt, deliver it without generating. If generation is unavailable, disclose that limitation and supply the assembled prompt without claiming the artwork exists.

## Check and deliver

When the result is inspectable, verify exact counts, views, framing, anatomy visibility, identity, clothing continuity, reference roles, and restrained rendering. Inspect both the overall composition and enlarged critical regions, especially hands, face, attachments, overlapping fabric, and crowded intersections. Use the quality-control checklist; do not accept a result merely because it looks polished at thumbnail size. Correct material misses with a focused edit where possible. Do not claim pixel-level consistency or production-ready model-sheet precision solely because it was requested; generated turnarounds may need further corrections.

Show artwork with concise delivery. Mention only consequential assumptions or unresolved limitations. Do not dump the internal prompt unless requested.
