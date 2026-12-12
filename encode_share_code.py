#!/usr/bin/env python3
"""Validate Thief__The_Dark_Project_Remastered.json and emit an AMMGAME1: share code."""
from __future__ import annotations

import base64
import json
import sys
import zlib
from pathlib import Path

PREFIX = "AMMGAME1:"
VALID_CASINGS = {"upper", "lower", "force_lower", "force_upper", "preserve"}


def validate_definition(defn: dict) -> None:
    if not isinstance(defn, dict):
        raise ValueError("Definition root must be a JSON object.")
    for key in ("name", "game_id", "exe_name"):
        val = defn.get(key)
        if not isinstance(val, str) or not val.strip():
            raise ValueError(f"Missing required non-empty string field '{key}'.")
    if defn.get("deploy_type") != "root":
        raise ValueError("deploy_type must be 'root'.")
    casing = defn.get("filemap_casing", "upper")
    if casing not in VALID_CASINGS:
        raise ValueError(f"Invalid filemap_casing '{casing}'.")

    rules = defn.get("custom_routing_rules", [])
    if not isinstance(rules, list):
        raise ValueError("custom_routing_rules must be a list.")
    for idx, rule in enumerate(rules):
        if not isinstance(rule, dict):
            raise ValueError(f"custom_routing_rules[{idx}] must be an object.")
        if not any(rule.get(k) for k in ("dest", "extensions", "folders", "filenames")):
            raise ValueError(f"custom_routing_rules[{idx}] has no destination or matcher.")

    whitelist = defn.get("restore_whitelist", [])
    if not isinstance(whitelist, list):
        raise ValueError("restore_whitelist must be a list.")
    for idx, entry in enumerate(whitelist):
        if not isinstance(entry, dict):
            raise ValueError(f"restore_whitelist[{idx}] must be an object.")
        if not any(entry.get(k) for k in ("extensions", "folders", "filenames")):
            raise ValueError(f"restore_whitelist[{idx}] must declare extensions, folders, or filenames.")


def encode_share_code(defn: dict) -> str:
    clean = {
        k: v
        for k, v in defn.items()
        if not k.startswith("_") and k != "game_id"
    }
    raw = json.dumps(clean, separators=(",", ":")).encode("utf-8")
    packed = zlib.compress(raw, 9)
    return PREFIX + base64.urlsafe_b64encode(packed).decode("ascii")


def decode_share_code(code: str) -> dict:
    text = "".join(code.split())
    if not text.startswith(PREFIX):
        raise ValueError("Missing AMMGAME1: prefix.")
    packed = base64.urlsafe_b64decode(text[len(PREFIX):].encode("ascii"))
    raw = zlib.decompressobj().decompress(packed, 1024 * 1024 + 1)
    return json.loads(raw.decode("utf-8"))


def main() -> int:
    def_path = Path(__file__).resolve().parent / "Thief__The_Dark_Project_Remastered.json"
    defn = json.loads(def_path.read_text(encoding="utf-8"))
    validate_definition(defn)
    code = encode_share_code(defn)
    decoded = decode_share_code(code)
    expected = {k: v for k, v in defn.items() if not k.startswith("_") and k != "game_id"}
    if decoded != expected:
        raise ValueError("Share-code round-trip mismatch.")
    print(code)
    return 0


if __name__ == "__main__":
    sys.exit(main())
