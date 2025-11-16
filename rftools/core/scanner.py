from .utils import run_cmd, log

async def generic_scan(command, parser):
    log(f"Ejecutando escaneo: {' '.join(command)}")
    output = await run_cmd(command, capture=True)
    if not output:
        return []
    return parser(output)

def parse_bluetoothctl_devices(output):
    devices = []
    for line in output.splitlines():
        if "Device" in line:
            parts = line.split(" ", 2)
            if len(parts) >= 3:
                mac, name = parts[1], parts[2]
                devices.append({"mac": mac, "name": name})
    return devices