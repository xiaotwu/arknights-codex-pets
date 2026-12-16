# Repository rules

This repository holds the published v2 pets. Read this file, `pets.json` and the current Git status before changing anything.

## Data

- `pets.json` is the only source for both catalogs. Edit it, then run `python3 scripts/update_catalog.py` and `git diff --check`. Never edit `CATALOG*.md` or `SHA256SUMS` by hand.
- Keep `README.md` (English, default) and `README.zh-CN.md` in step, including the class counts.
- Each pet has `pets/<id>/pet.json`, `pets/<id>/spritesheet.webp`, `previews/<id>.webp` and `previews/thumbs/<id>.webp`. There are no v1 sheets.
- IDs are lowercase English names joined with hyphens. Endfield IDs start with `arknights-endfield-`. Keep existing IDs.
- `displayName` is the operator's Chinese name. The description names the outfit and says what they wear.
- If an outfit has no confirmed official English name, leave `outfit.en` as `null`. Do not invent one.
- Do not add codex-pets.net links or publish there. Do not invent share links.

## Installer

- `install.py` uses only the Python standard library. It installs all pets, whole classes or named pets. Without arguments it serves `assets/picker.html` on 127.0.0.1; `--text` asks in the terminal instead. It skips pets that are already there and never overwrites them.
- Keep the picker local: bind to 127.0.0.1, check the Host header and require the token for API calls. Keep its Chinese and English text in step.
- Test it with `--dest` and a temporary folder, never with the real pets folder.

## Artwork

- Sheets are 1536 × 2288 lossless WebP with a transparent background. Check the decoded pixels after converting.
- The style is chibi: about 3.5 heads tall, a dark outline and flat colours with one shadow tone. Keep the hair, clothes and accessories of the official art in full; do not simplify them.
- Hands are empty. Outside the two running rows the body faces the viewer, and motion must look natural, not twisted.
- Look at every changed frame at native size on black, white and grey. Fix white edges, haze and colour fringes before publishing.
- Arms swing opposite to the legs when running. Accessories stay on the same side of the body.
- Keep official illustrations out of the repository. Link to the source instead.

## Publishing

- Confirm with the owner before pushing, deleting a published pet, or changing pets in a ChatGPT account.
- The desktop app uploads every new folder in `~/.codex/pets` to the signed-in account. Do not install pets there without asking.
- Report only what was checked. Passing the format check does not show how an animation looks.
