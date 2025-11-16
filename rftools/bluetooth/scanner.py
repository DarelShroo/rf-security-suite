from ..core.utils import run_cmd, log
from ..core.scanner import parse_bluetoothctl_devices
import asyncio

async def scan(wait_time=None):
    from ..core.utils import load_config
    config = load_config()
    wait_time = wait_time or config['bluetooth']['default_scan_time']
    interface = config['bluetooth']['interface']

    log(f"Escaneando Bluetooth en {interface} por {wait_time}s...")
    await run_cmd(['bluetoothctl', 'scan', 'on'])
    await asyncio.sleep(wait_time)
    await run_cmd(['bluetoothctl', 'scan', 'off'])
    output = await run_cmd(['bluetoothctl', 'devices'], capture=True)
    devices = parse_bluetoothctl_devices(output or "")
    for d in devices:
        print(f"  [+] {d['mac']} - {d['name']}")
    log(f"{len(devices)} dispositivos encontrados")
    return devices