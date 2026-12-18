#!/usr/bin/env python3
"""
Offline English toolbox lookup CLI and module.
Maps tools/cards.json IDs plus sound to vetted popular programs and MCPs,
official URLs, concrete commands, and requirements.
"""

import argparse
import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "toolbox.json"


def _load_data() -> dict[str, list[dict]]:
    if not DATA_FILE.exists():
        return {}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


TOOLBOX_DATA = _load_data()


def lookup(category: str) -> list[dict]:
    """
    Offline English lookup of vetted popular programs, MCPs, official URLs,
    concrete commands, and requirements for a given category.

    Args:
        category: Category string (e.g., 'search', 'sound', 'blender').

    Returns:
        List of dictionaries containing vetted tool definitions.
    """
    if not isinstance(category, str) or not category.strip():
        return []

    query = category.strip().lower()

    # 1. Exact match against catalog key
    if query in TOOLBOX_DATA:
        return TOOLBOX_DATA[query]

    # 2. Case-insensitive key match
    for key, items in TOOLBOX_DATA.items():
        if key.lower() == query:
            return items

    # 3. Key containment match
    for key, items in TOOLBOX_DATA.items():
        if query in key.lower() or key.lower() in query:
            return items

    # 4. Deep search inside item attributes (name, category, description, command)
    matched = []
    seen = set()
    for key, items in TOOLBOX_DATA.items():
        for item in items:
            name = item.get("name", "").lower()
            cat = item.get("category", "").lower()
            desc = item.get("description", "").lower()
            cmd = item.get("command", "").lower()

            if query == name or query == cat or query in name or query in desc or query in cmd:
                item_id = (item.get("name"), item.get("command"))
                if item_id not in seen:
                    seen.add(item_id)
                    matched.append(item)

    return matched


def main():
    parser = argparse.ArgumentParser(
        description="Forge Toolbox - Offline lookup for vetted programs, MCPs, URLs, commands, and requirements."
    )
    parser.add_argument(
        "category",
        nargs="?",
        help="Category to look up (e.g. search, sound, blender, ai)",
    )
    parser.add_argument(
        "-l",
        "--list",
        action="store_true",
        help="List all available toolbox categories",
    )

    args = parser.parse_args()

    if args.list:
        categories = sorted(TOOLBOX_DATA.keys())
        for cat in categories:
            print(cat)
        sys.exit(0)

    if not args.category:
        parser.print_help()
        sys.exit(1)

    results = lookup(args.category)
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
