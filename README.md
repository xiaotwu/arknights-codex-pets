![Terra on duty: Texas the Omertosa, Suzuran, Clementia, Skadi the Corrupting Heart and Virtuosa](assets/banner.webp)

# Arknights desk operators

**English** | [简体中文](README.zh-CN.md)

Doctor, 83 operators are ready for desk deployment.

These are fan-made chibi pets from *Arknights* and *Arknights: Endfield* for the Codex and ChatGPT desktop app. 69 of them wear a named outfit from the game. They face you while idle, run when you drag them, and turn their heads toward the cursor as you type.

**[Open the operator files](CATALOG.md)** for every operator's animation, outfit name and a description of what they wear, sorted by class.

| Class | Operators | Including |
| --- | ---: | --- |
| [Vanguard](CATALOG.md#vanguard) | 6 | Bagpipe, Saileach, Flametail, Ines |
| [Guard](CATALOG.md#guard) | 15 | Surtr, Irene, Qiubai, Talulah |
| [Defender](CATALOG.md#defender) | 10 | Nian, Mudrock, Horn, Shu |
| [Sniper](CATALOG.md#sniper) | 12 | Rosmontis, Wiš'adel, Typhon, Fiammetta |
| [Caster](CATALOG.md#caster) | 15 | Dusk, Goldenglow, Ceobe, Mostima |
| [Medic](CATALOG.md#medic) | 3 | Kal'tsit, Nightingale, Reed the Flame Shadow |
| [Supporter](CATALOG.md#supporter) | 12 | Suzuran, Ling, Virtuosa, Skadi the Corrupting Heart |
| [Specialist](CATALOG.md#specialist) | 9 | Texas the Omertosa, Specter the Unchained, Ascalon |
| [Endfield](CATALOG.md#endfield) | 1 | Si |

## Deploy an operator

> [!IMPORTANT]
> When the app finds a new pet, it uploads it to the account you are signed in to, and the settings page has no delete button. Check which account is active first, and deploy only the operators you want.

### Choose or deploy everyone

This needs Python 3. Download the repository and start the installer:

```bash
git clone --depth 1 https://github.com/xiaotwu/arknights-codex-pets.git
cd arknights-codex-pets
python3 install.py
```

A page opens in your browser with every operator. Hover to see them move, click to select, and press **Deploy** to install them together. You can select a whole class, everything a search finds, or all 83 at once. The page runs only on your computer. Close it with **Finish and quit**, or press Ctrl+C in the terminal.

You can also say what you want directly:

| Command | Deploys |
| --- | --- |
| `python3 install.py suzuran 泥岩 "Texas the Omertosa"` | the operators you name, by codename, English name or Chinese name |
| `python3 install.py --class Guard --class Medic` | whole classes; `Endfield` works too |
| `python3 install.py --all` | all 83, which also uploads all 83 to your account |

- `--text` gives you a numbered list in the terminal instead of the page.
- `--list` shows every codename.
- `--dest PATH` uses a different pets folder, for other tools that read the same v2 format.

On Windows, use `py -3` instead of `python3`. Operators you already have are skipped, never overwritten.

### One operator without the repository

Put a codename from the [operator files](CATALOG.md) on the first line, then run this in a macOS or Linux terminal:

```bash
id=suzuran
dir="${CODEX_HOME:-$HOME/.codex}/pets/$id"
url="https://raw.githubusercontent.com/xiaotwu/arknights-codex-pets/main/pets/$id"
mkdir -p "$dir" && curl -fsSL "$url/pet.json" -o "$dir/pet.json" && curl -fsSL "$url/spritesheet.webp" -o "$dir/spritesheet.webp"
```

### Put them on duty

1. In the app, open **Settings → Mini & Pets**.
2. Press the refresh button next to **My pets** and choose an operator.
3. Press **Show mini** to bring them onto your desktop.

If an operator doesn't appear, check that `~/.codex/pets/<codename>/` contains both `pet.json` and `spritesheet.webp`.

### Update an operator

The app uploads each folder name once and then keeps using the copy in your account, so replacing the files changes nothing. To get a new version, put the new files in a folder with a different name, such as `suzuran-2`, and refresh.

## On duty

Each operator has nine animations and looks in sixteen directions.

| When | The operator |
| --- | --- |
| Idle | stands facing you, breathing and blinking |
| Dragged left or right | runs that way |
| Hovered over | jumps on the spot |
| Greeting you | waves |
| Waiting for your reply | holds out a hand |
| Working | thinks and gestures |
| Reviewing | looks down to study the work |
| A task fails | hangs their head |
| You type | turns their head toward the cursor |

## Technical file

```text
pets/<codename>/pet.json            name, description and version
pets/<codename>/spritesheet.webp    lossless animation sheet
previews/<codename>.webp            animated preview
pets.json                           data for every operator
```

Sheets use the v2 format: 1536 × 2288 pixels, 8 columns by 11 rows, 192 × 208 per cell, transparent background. Use `SHA256SUMS` to check downloaded files.

After changing `pets.json` or a sheet, run `python3 scripts/update_catalog.py`. It checks every operator and regenerates both catalogs and the checksums.

## Credits

This is an unofficial, non-commercial fan project independent of Hypergryph, Yostar and OpenAI. The character designs, names and original assets of *Arknights*, *Arknights: Endfield* and their crossover titles belong to their respective rights holders.

The animation sheets are fan works made with AI image tools, using official illustrations as reference. No official illustrations are included here. Operator and outfit names follow [PRTS](https://prts.wiki/), and the catalog links a source for each operator.
