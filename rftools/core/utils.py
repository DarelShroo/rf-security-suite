import asyncio
import subprocess
import sys
from datetime import datetime
import yaml
import os

CONFIG = None

def load_config():
    global CONFIG
    if CONFIG is None:
        config_path = os.path.join(os.path.dirname(__file__), "../../config.yaml")
        with open(config_path, 'r') as f:
            CONFIG = yaml.safe_load(f)
    return CONFIG

def log(msg: str, level: str = "INFO"):
    config = load_config()
    if config['general'].get('log_level', 'INFO') == 'DEBUG' or level in ['ERROR', 'WARNING']:
        print(f"[{level}] {datetime.now().strftime('%H:%M:%S')} | {msg}")

async def run_cmd(cmd, capture=False, timeout=30):
    try:
        proc = await asyncio.create_subprocess_exec(
            *cmd,
            stdout=asyncio.subprocess.PIPE if capture else subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        if capture:
            stdout, _ = await asyncio.wait_for(proc.communicate(), timeout)
            return stdout.decode().strip()
        else:
            await asyncio.wait_for(proc.wait(), timeout)
            return None
    except Exception as e:
        log(f"Error ejecutando: {' '.join(cmd)} → {e}", "ERROR")
        return None

def require_sudo():
    if os.geteuid() != 0 and load_config()['general']['require_sudo']:
        print("[ERROR] Este script requiere sudo")
        sys.exit(1)