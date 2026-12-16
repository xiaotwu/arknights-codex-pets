#!/usr/bin/env python3
"""Install all or selected pets from this repository into a local pets folder.

Run without arguments to choose them on a local web page.
"""

import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import sys
import threading
from urllib.parse import urlsplit
import webbrowser

ROOT = Path(__file__).resolve().parent
FILES = ("pet.json", "spritesheet.webp")
GROUPS = {"Vanguard": "先锋", "Guard": "近卫", "Defender": "重装", "Sniper": "狙击", "Caster": "术师",
          "Medic": "医疗", "Supporter": "辅助", "Specialist": "特种", "Endfield": "终末地"}


def group_of(pet):
    return "Endfield" if pet["game"] == "Arknights: Endfield" else pet["class"]


def load_roster():
    """Return every pet in the order the catalog shows them."""
    pets = json.loads((ROOT / "pets.json").read_text(encoding="utf-8"))["pets"]
    for pet in pets:
        for name in FILES:
            path = ROOT / "pets" / pet["id"] / name
            if path.is_symlink() or not path.is_file():
                raise ValueError(f"Missing file: {path}")
    order = list(GROUPS)
    return sorted(pets, key=lambda pet: order.index(group_of(pet)))


def find_pet(pets, query):
    """Match an ID, or an exact Chinese or English name."""
    wanted = query.strip().casefold()
    return [pet for pet in pets
            if wanted in (pet["id"], pet["name"]["zh"].casefold(), pet["name"]["en"].casefold())]


def find_group(pets, query):
    wanted = query.strip().casefold()
    return [pet for pet in pets
            if wanted in (group_of(pet).casefold(), GROUPS[group_of(pet)])]


def parse_choice(pets, text):
    """Read a picker answer: all, numbers, ranges, names or classes."""
    chosen = []
    for part in filter(None, (p.strip() for p in re.split(r"[,，、;；]", text))):
        words = [part] if find_pet(pets, part) else part.split()
        for word in words:
            span = re.fullmatch(r"(\d+)(?:-(\d+))?", word)
            if word.casefold() in ("all", "全部"):
                found = pets
            elif span:
                first, last = int(span[1]), int(span[2] or span[1])
                if not 1 <= first <= last <= len(pets):
                    raise LookupError(word)
                found = pets[first - 1:last]
            else:
                found = find_pet(pets, word) or find_group(pets, word)
            if not found:
                raise LookupError(word)
            chosen += [pet for pet in found if pet not in chosen]
    return chosen


def is_installed(pet, destination):
    target = destination / pet["id"]
    return target.exists() or target.is_symlink()


def choose(pets, destination):
    """Ask which pets to install. Return None if the user quits."""
    group = None
    for number, pet in enumerate(pets, 1):
        if group_of(pet) != group:
            group = group_of(pet)
            print(f"\n{GROUPS[group]} {group}")
        mark = "  [installed 已安装]" if is_installed(pet, destination) else ""
        print(f"  {number:>2}  {pet['name']['zh']} / {pet['name']['en']} · {pet['outfit']['zh']}{mark}")
    print("\nType all, numbers (1 3 5-8), names or classes. Separate names with commas. q quits.")
    print("输入 all（全部）、编号（1 3 5-8）、名字或职业；名字之间用逗号隔开。输入 q 退出。")
    while True:
        answer = input("> ").strip()
        if answer.casefold() in ("q", "quit", "exit"):
            return None
        try:
            chosen = parse_choice(pets, answer)
        except LookupError as error:
            print(f"Not found 没有找到: {error.args[0]}")
            continue
        if not chosen:
            continue
        print(f"{len(chosen)}: " + "、".join(pet["name"]["zh"] for pet in chosen))
        print("The app uploads each new pet to the account you are signed in to.")
        print("应用会把新宠物上传到当前登录的账号。")
        if input("Install? 安装吗？ [y/N] ").strip().casefold() in ("y", "yes", "是"):
            return chosen


def install(pets, destination):
    """Copy pets and return (installed, skipped). Undo this run's copies on failure."""
    installed, skipped = [], []
    try:
        for pet in pets:
            target = destination / pet["id"]
            if is_installed(pet, destination):
                skipped.append(target)
                continue
            target.mkdir(parents=True)
            installed.append(target)
            for name in FILES:
                shutil.copy2(ROOT / "pets" / pet["id"] / name, target / name)
    except BaseException:
        for target in reversed(installed):
            shutil.rmtree(target, ignore_errors=True)
        raise
    return installed, skipped


class PickerServer(ThreadingHTTPServer):
    """Serve the picker page to this computer only."""

    daemon_threads = True

    def __init__(self, pets, destination):
        super().__init__(("127.0.0.1", 0), PickerHandler)
        self.pets, self.destination = pets, destination
        self.token = secrets.token_urlsafe(24)
        self.lock = threading.Lock()
        self.host = f"127.0.0.1:{self.server_address[1]}"
        self.files = {"/": ROOT / "assets/picker.html"}
        for pet in pets:
            for path in (f"previews/{pet['id']}.webp", f"previews/thumbs/{pet['id']}.webp"):
                self.files["/" + path] = ROOT / path


class PickerHandler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, status, body, kind="application/json", cache="no-store"):
        if not isinstance(body, bytes):
            body = json.dumps(body, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", cache)
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'unsafe-inline'; "
                         "style-src 'unsafe-inline'; img-src 'self' data:; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(body)

    def allowed(self, api):
        """Refuse other sites, and API calls that lack this run's token."""
        token = self.headers.get("X-Picker-Token", "")
        if self.headers.get("Host") == self.server.host and (
                not api or secrets.compare_digest(token.encode(), self.server.token.encode())):
            return True
        self.reply(403, {"error": "Open the address printed in the terminal."})
        return False

    def do_GET(self):
        server, path = self.server, urlsplit(self.path).path
        if not self.allowed(path.startswith("/api/")):
            return
        if path == "/api/pets":
            pets = [{**pet, "group": group_of(pet), "installed": is_installed(pet, server.destination)}
                    for pet in server.pets]
            groups = [{"id": key, "en": key, "zh": zh} for key, zh in GROUPS.items()]
            self.reply(200, {"pets": pets, "groups": groups, "dest": str(server.destination)})
        elif path in server.files and server.files[path].is_file():
            page = path == "/"
            self.reply(200, server.files[path].read_bytes(), "text/html; charset=utf-8" if page else "image/webp",
                       "no-store" if page else "max-age=3600")
        else:
            self.reply(404, {"error": "Not found"})

    def do_POST(self):
        server = self.server
        if not self.allowed(True):
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            if not 0 < length <= 100_000:
                raise ValueError("Bad request")
            data = json.loads(self.rfile.read(length))
            if self.path == "/api/quit":
                self.reply(200, {})
                threading.Thread(target=server.shutdown).start()
                return
            known = {pet["id"]: pet for pet in server.pets}
            if self.path != "/api/install" or not data["ids"]:
                raise ValueError("Bad request")
            chosen = [known[pet_id] for pet_id in dict.fromkeys(data["ids"])]
        except (ValueError, KeyError, TypeError):
            self.reply(400, {"error": "Bad request"})
            return
        try:
            with server.lock:
                installed, skipped = install(chosen, server.destination)
        except OSError as error:
            self.reply(500, {"error": str(error)})
            return
        for target in installed:
            print(f"Installed: {target}", flush=True)
        self.reply(200, {"installed": [t.name for t in installed], "skipped": [t.name for t in skipped]})


def can_open_browser():
    if os.environ.get("SSH_CONNECTION"):
        return False
    return sys.platform in ("darwin", "win32") or bool(os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"))


def run_picker(pets, destination, open_page):
    with PickerServer(pets, destination) as server:
        url = f"http://{server.host}/?t={server.token}"
        print(f"Choose your pets in the browser 在浏览器里选择:\n  {url}")
        print("Press Ctrl+C here to quit 按 Ctrl+C 退出.", flush=True)
        if open_page:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pets", nargs="*", metavar="PET",
                        help="pet ID, Chinese name or English name, e.g. suzuran or 铃兰")
    parser.add_argument("--all", action="store_true", help="install every pet")
    parser.add_argument("--class", dest="groups", action="append", default=[], metavar="CLASS",
                        help="install a whole class, e.g. Guard, 近卫 or Endfield; can be repeated")
    parser.add_argument("--list", action="store_true", help="list every pet and exit")
    parser.add_argument("--text", action="store_true", help="choose in the terminal instead of the browser")
    parser.add_argument("--web", action="store_true", help="serve the web page without opening a browser")
    parser.add_argument("--dest", type=Path,
                        default=Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "pets",
                        help="pets folder (default: $CODEX_HOME/pets or ~/.codex/pets)")
    args = parser.parse_args()
    if args.all and (args.pets or args.groups):
        parser.error("use --all on its own")
    if (args.text or args.web) and (args.all or args.pets or args.groups or args.list or args.text == args.web):
        parser.error("use --text or --web on its own")
    destination = args.dest.expanduser().absolute()
    try:
        roster = load_roster()
        if args.list:
            for pet in roster:
                print(f"{pet['id']}\t{pet['name']['zh']} / {pet['name']['en']}\t{group_of(pet)}\t{pet['outfit']['zh']}")
            return 0
        selected = list(roster) if args.all else []
        for queries, find, kind in ((args.groups, find_group, "class"), (args.pets, find_pet, "pet")):
            for query in queries:
                found = find(roster, query)
                if not found:
                    parser.error(f"unknown {kind}: {query} (see --list)")
                selected += [pet for pet in found if pet not in selected]
        if not selected:
            if not args.web and not sys.stdin.isatty():
                parser.error("name at least one pet, or use --class or --all (see --list)")
            if args.web or not args.text and can_open_browser():
                run_picker(roster, destination, not args.web)
                return 0
            selected = choose(roster, destination)
            if selected is None:
                return 0
        installed, skipped = install(selected, destination)
    except (EOFError, KeyboardInterrupt):
        print("\nCancelled, nothing installed.", file=sys.stderr)
        return 130
    except (OSError, ValueError, KeyError) as error:
        print(f"Error, nothing installed: {error}", file=sys.stderr)
        return 1
    for target in installed:
        print(f"Installed: {target}")
    for target in skipped:
        print(f"Skipped, already there: {target}")
    print(f"{len(installed)} installed, {len(skipped)} skipped.")
    if installed:
        print("In the app, open Settings > Mini & Pets, press Refresh, then choose your pet.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
