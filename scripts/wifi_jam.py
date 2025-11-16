#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import argparse
from rftools.wifi.jammer import wifi_jammer
from rftools.core.utils import require_sudo
require_sudo()
parser = argparse.ArgumentParser()
parser.add_argument("--band", choices=["2.4", "5", "6", "all"], default="all")
args = parser.parse_args()
import asyncio
asyncio.run(wifi_jammer(args.band))