import asyncio
from ..bluetooth.scanner import scan as bt_scan
from ..wifi.scanner import scan as wifi_scan

async def main_menu():
    while True:
        print("\n" + "="*60)
        print("RF SECURITY SUITE")
        print("="*60)
        print("1. Bluetooth Scan")
        print("2. WiFi Scan")
        print("0. Salir")
        choice = input("\nOpción: ").strip()
        if choice == "1":
            await bt_scan()
        elif choice == "2":
            await wifi_scan()
        elif choice == "0":
            break
        input("Enter para continuar...")

if __name__ == "__main__":
    from ..core.utils import require_sudo
    require_sudo()
    asyncio.run(main_menu())