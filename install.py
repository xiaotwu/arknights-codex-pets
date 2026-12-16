#!/usr/bin/env python3
"""Install pets from this repository into your local Codex pets folder."""

import argparse
import json
import os
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parent
FILES = ("pet.json", "spritesheet.webp")


def load_roster():
    pets = json.loads((ROOT / "pets.json").read_text(encoding="utf-8"))["pets"]
    for pet in pets:
        for name in FILES:
            path = ROOT / "pets" / pet["id"] / name
            if path.is_symlink() or not path.is_file():
                raise ValueError(f"Missing file: {path}")
    return pets


def find(pets, query):
    """Match an ID, or an exact Chinese or English name."""
    wanted = query.strip().casefold()
    for pet in pets:
        if wanted in (pet["id"], pet["name"]["zh"].casefold(), pet["name"]["en"].casefold()):
            return pet
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pets", nargs="*", metavar="PET",
                        help="pet ID, Chinese name or English name, e.g. suzuran or 铃兰")
    parser.add_argument("--list", action="store_true", help="list every pet and exit")
    parser.add_argument("--all", action="store_true", help="install every pet")
    parser.add_argument("--dest", type=Path,
                        default=Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")) / "pets",
                        help="pets folder (default: $CODEX_HOME/pets or ~/.codex/pets)")
    args = parser.parse_args()
    created = []
    try:
        roster = load_roster()
        if args.list:
            for pet in roster:
                outfit = pet["outfit"]
                print(f"{pet['id']}\t{pet['name']['zh']} / {pet['name']['en']}\t{outfit['zh']}")
            return 0
        if args.all == bool(args.pets):
            parser.error("name at least one pet, or use --all (see --list)")
        selected = roster if args.all else []
        for query in args.pets:
            pet = find(roster, query)
            if pet is None:
                parser.error(f"unknown pet: {query} (see --list)")
            if pet not in selected:
                selected.append(pet)
        destination = args.dest.expanduser().absolute()
        for pet in selected:
            target = destination / pet["id"]
            if target.exists() or target.is_symlink():
                raise FileExistsError(f"Already installed, nothing changed: {target}")
        for pet in selected:
            target = destination / pet["id"]
            target.mkdir(parents=True)
            created.append(target)
            for name in FILES:
                shutil.copy2(ROOT / "pets" / pet["id"] / name, target / name)
    except (OSError, ValueError, KeyError) as error:
        for target in reversed(created):
            shutil.rmtree(target, ignore_errors=True)
        print(f"Error: {error}", file=sys.stderr)
        return 1
    for target in created:
        print(f"Installed: {target}")
    print("In the app, open Settings > Mini & Pets, press Refresh, then choose your pet.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
