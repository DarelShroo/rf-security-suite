#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import argparse
from rftools.bluetooth.l2ping_flood import l2ping_flood
from rftools.core.utils import require_sudo
require_sudo()
parser = argparse.ArgumentParser()
parser.add_argument("target")
parser.add_argument("-s", "--size", type=int)
parser.add_argument("-t", "--threads", type=int)
parser.add_argument("-d", "--duration", type=int)
args = parser.parse_args()
import asyncio
asyncio.run(l2ping_flood(args.target, args.size, args.threads, args.duration))