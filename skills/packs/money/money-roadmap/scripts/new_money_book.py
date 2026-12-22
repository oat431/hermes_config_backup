"""Create a money book from the blank template, if there isn't one yet.

    python new_money_book.py <folder>          create <folder>/money-book.xlsx
    python new_money_book.py <folder> --check  only say what would happen

Never overwrites. Refuses a folder inside a Git repository, unless the user has
said that this repository is private: --private-repo-confirmed. Needs only Python.
"""
import argparse
import shutil
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

TEMPLATE = Path(__file__).resolve().parent.parent / "templates" / "money-book.xlsx"

p = argparse.ArgumentParser(description="Create a money book if there is none.")
p.add_argument("folder", type=Path)
p.add_argument("--check", action="store_true")
p.add_argument("--private-repo-confirmed", action="store_true")
a = p.parse_args()

folder = a.folder.expanduser().resolve()
if not folder.is_dir():
    sys.exit(f"no such folder: {folder}")

books = sorted(f for f in folder.glob("*.xlsx") if "money" in f.name.lower() and not f.name.startswith("~$"))
if books:
    print("exists, nothing done:", *books, sep="\n  ")
    sys.exit(0)

repo = next((d for d in (folder, *folder.parents) if (d / ".git").exists()), None)
if repo and not a.private_repo_confirmed:
    sys.exit(f"refused: {folder} is inside the Git repository {repo}. It may be public.")

parts = [x.lower() for x in folder.parts]
if any(x.startswith(("onedrive", "dropbox", "google drive", "my drive")) for x in parts):
    print("note: this folder is synchronised to a cloud service")

target = folder / "money-book.xlsx"
if a.check:
    print("would create:", target)
else:
    shutil.copyfile(TEMPLATE, target)
    print("created:", target)
