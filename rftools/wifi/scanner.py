from ..core.utils import run_cmd, log
import asyncio

async def scan(interface=None):
    from ..core.utils import load_config
    config = load_config()
    interface = interface or config['wifi']['interface']

    log(f"Escaneando WiFi en {interface}...")
    await run_cmd(['ip', 'link', 'set', interface, 'down'])
    await run_cmd(['iw', 'dev', interface, 'set', 'type', 'monitor'])
    await run_cmd(['ip', 'link', 'set', interface, 'up'])

    result = await run_cmd(['iw', 'dev', interface, 'scan'], capture=True)
    # Parse simple
    networks = []
    if result:
        for line in result.split('\n'):
            if 'BSS' in line:
                mac = line.split()[1].split('(')[0]
                networks.append({'bssid': mac})
    print(f"{len(networks)} redes encontradas")
    return networks