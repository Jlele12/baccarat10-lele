#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe (u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "Home Baccarat Rouge 540: warm saffron in amber, a whisper of jasmine, one violet-soft wood note, and enough sweet almond air to make a hallway feel expensive."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
