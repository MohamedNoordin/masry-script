#!/usr/bin/env python3

import sys
import json
import re
from pathlib import Path

# --- Parse CLI args ---
args = sys.argv[1:]

if not args:
    print("Usage: python demasrify.py <input-file-or-dir> [-d dict.json] [-o output-file-or-dir]", file=sys.stderr)
    sys.exit(1)

input_path = None
dict_path = "./dictionaries/py.json"
output_path = None

i = 0
while i < len(args):
    arg = args[i]
    if input_path is None and not arg.startswith("-"):
        input_path = Path(arg)
    elif arg == "-d":
        i += 1
        dict_path = Path(args[i])
    elif arg == "-o":
        i += 1
        output_path = Path(args[i])
    i += 1

if input_path is None:
    print("Error: No input file or directory provided.", file=sys.stderr)
    sys.exit(1)

# --- Set default output if not provided ---
if output_path is None:
    if input_path.is_file():
        output_path = Path("output.py")
    else:
        output_path = Path("output_dir")  # default output directory

# --- Read dictionary ---
with open(dict_path, "r", encoding="utf-8") as f:
    dictionary = json.load(f)

# --- Invert dict for value -> key replacement ---
inverted_dict = {v: k for k, v in dictionary.items()}
escaped_keys = sorted([re.escape(k) for k in inverted_dict.keys()], key=len, reverse=True)
pattern = r"(?<!\w)(" + "|".join(escaped_keys) + r")(?!\w)"
regex = re.compile(pattern)

# --- Mask Python comments and strings ---
comment_regex = re.compile(r"#.*|('{3}|\"{3})(?:.|\n)*?\1")
string_regex = re.compile(
    r"""(
        '''(?:\\.|[^\\])*?'''        # triple-single-quoted
      | \"\"\"(?:\\.|[^\\])*?\"\"\"  # triple-double-quoted
      | '(?:\\.|[^\\\n])*?'          # single-quoted
      | "(?:\\.|[^\\\n])*?"          # double-quoted
    )""",
    re.VERBOSE | re.DOTALL
)

def process_text(text):
    masks = []

    def mask_match(match):
        masks.append(match.group(0))
        return f"__MASK_{len(masks)-1}__"

    # mask comments and strings
    text_masked = comment_regex.sub(mask_match, text)
    text_masked = string_regex.sub(mask_match, text_masked)

    # replace values with keys
    result_masked = regex.sub(lambda m: inverted_dict.get(m.group(0), m.group(0)), text_masked)

    # restore masked comments and strings
    result = re.sub(r"__MASK_(\d+)__", lambda m: masks[int(m.group(1))], result_masked)
    return result

# --- Process single file or directory ---
if input_path.is_file():
    text = input_path.read_text(encoding="utf-8")
    result = process_text(text)

    if output_path.is_dir():
        output_file = output_path / input_path.name
    else:
        output_file = output_path

    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(result, encoding="utf-8")
    print(f"Processed: {input_path} -> {output_file}")

elif input_path.is_dir():
    for file in input_path.rglob("*.py"):  # only process .py files
        text = file.read_text(encoding="utf-8")
        result = process_text(text)

        # Preserve directory structure
        relative_path = file.relative_to(input_path)
        output_file = output_path / relative_path
        output_file.parent.mkdir(parents=True, exist_ok=True)
        output_file.write_text(result, encoding="utf-8")
        print(f"Processed: {file} -> {output_file}")

else:
    print("Error: Input path is neither a file nor a directory.", file=sys.stderr)
    sys.exit(1)