#!/usr/bin/env python
import sys
import runpy

sys.argv = [sys.argv[0]] + sys.argv[1:]  # optional, just ensures argv is passed
runpy.run_path("demasrify.py", run_name="__main__")