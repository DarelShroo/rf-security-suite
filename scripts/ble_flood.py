#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from rftools.bluetooth.ble_flood import ble_flood
from rftools.core.utils import require_sudo
require_sudo()
import asyncio
asyncio.run(ble_flood())