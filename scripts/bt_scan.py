#!/usr/bin/env python3
"""
bt_scan.py - Escáner Bluetooth simple
Uso: python scripts/bt_scan.py [--time 10]
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import argparse
import asyncio
from rftools.bluetooth.scanner import scan
from rftools.core.utils import require_sudo

def main():
    parser = argparse.ArgumentParser(description="Escáner Bluetooth")
    parser.add_argument("--time", type=int, default=None, help="Tiempo de escaneo en segundos (default: config)")
    args = parser.parse_args()

    require_sudo()
    asyncio.run(scan(wait_time=args.time))

if __name__ == "__main__":
    main()