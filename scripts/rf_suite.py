#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from rftools.suite.main import main_menu
from rftools.core.utils import require_sudo
require_sudo()
import asyncio
asyncio.run(main_menu())