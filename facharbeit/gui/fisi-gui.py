#!/usr/bin/env python3
"""Start the FISI GUI: python3 gui/fisi-gui.py [--project DIR]"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fisi_gui.server import main  # noqa: E402

sys.exit(main())
