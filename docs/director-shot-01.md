# Shot 01 · The Reading Room

**Interaction study only.** The camera move is still waiting for source material. Keep this PR in draft. No release or second shot is approved.

[Download the standalone preview](../prototypes/reading-room-shot-01.html) and open it in a browser. The room is entirely local. The wordmark and library link lead back to the existing website.

## What the visitor controls now

[Woodlight](https://www.woodlight.fr/) uses a small moving subject to direct attention through a scene. This study adopts that interaction using the butterfly already present on Aesoap's homepage. It uses no Woodlight art, code, typography or audio.

| Scroll | Visible action |
| --- | --- |
| Start | The visitor sees the amber pump and the reading chair. The butterfly starts near the left flowers on wide screens and above the chair when the flowers fall outside a narrow crop. |
| 43% | The butterfly sweeps above the reader and dips toward the open book. |
| 72% | Its path crosses behind the opaque pump collar. A fixed silhouette clips the insect alone. |
| End | It settles among the white flowers above the candle. The product and label remain clear. |

Native scroll controls position, wing phase and landing in both directions. The bottom button visits the book, the flowers and the starting position. The photograph stays in its original perspective. There is no animated lighting, background displacement, product layer or artificial camera push.

The full 1672 × 941 photograph is the same first embedded WebP in `prototypes/dynamic-homepage.html` assembled by `scripts/reference-281-r7-home.py`. The butterfly uses the same prototype's near and far wings, body and resting pose. The guide uses the same right-aligned crop as the photograph. In still mode the guide and scroll extension disappear. The image and links remain available without JavaScript.

## What is needed for the intended camera move

Begin one short step back and left of the existing composition, at the seated reader's eye level. Pass the foreground flowers. Reveal the chair arm and book. Stop beside the near corner of the stone table, with the original window and candle still illuminating the bottle. The minimum practical source is one uninterrupted, stabilized take along this path in the same set, or an equivalent view from the original editable scene. Keep focal length, exposure, white balance and light positions fixed. Check the reader, bottle and contact shadows at the beginning, middle and end.

## Review

The previous projection and its browser checks apply to commit `daed78c` only. The current motion is an interaction study. Check for clean occlusion, visible wings above the book, accurate landing, stable text, an unobstructed bottle from pump to base, and reversible scroll. Cross-browser review and creative sign-off remain pending.

After the existing candidate build has assembled `site/reading-room`, regenerate the preview and run the browser checks from the repository root.

```sh
python3 scripts/immersive-room-preview.py prototypes/reading-room-shot-01.html
python3 scripts/immersive-room-qa.py "file://$PWD/prototypes/reading-room-shot-01.html"
AESOAP_BROWSER=webkit python3 scripts/immersive-room-qa.py "file://$PWD/prototypes/reading-room-shot-01.html"
```
