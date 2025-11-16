# RF Security Tools Suite

Suite profesional para auditoría de seguridad inalámbrica (Bluetooth, WiFi, BLE, BR/EDR, etc.)

**Solo para uso educativo y en dispositivos propios.**

---

## Instalación

```bash
# Dependencias del sistema (Ubuntu/Debian)
sudo apt update
sudo apt install -y bluetooth bluez bluez-hcidump \\
    aircrack-ng mdk4 iw wireless-tools hciconfig hcitool \\
    bluetoothctl btmgmt

# Python
pip install -r requirements.txt
```

---

## Estructura

```
badblue/
├── rftools/          ← Módulos reutilizables de la librería
├── scripts/          ← Scripts ejecutables
├── .venv/            ← Entorno virtual de Python
├── config.yaml       ← Fichero de configuración
└── README.md
```

---

## Uso rápido

> **Importante:** Todos los scripts deben ejecutarse con `sudo` para tener los permisos necesarios para acceder al hardware de red.

```bash
# Escanear Bluetooth
sudo python3 scripts/bt_scan.py

# Flood L2CAP (DoS Bluetooth Classic)
sudo python3 scripts/bt_flood.py AC:80:0A:7E:1F:B1 -t 10 -s 600

# Flood BLE (Advertising spam)
sudo python3 scripts/ble_flood.py --target 00:18:09:3B:48:07

# Jammer BR/EDR (Bluetooth Classic)
sudo python3 scripts/bredr_jam.py

# Jammer WiFi (2.4 + 5 GHz)
sudo python3 scripts/wifi_jam.py --band all

# Suite completa (menú interactivo)
sudo python3 scripts/rf_suite.py
```

---

## Advertencia Legal

> Este software es **solo para pruebas en dispositivos propios**.  
> El uso no autorizado puede violar leyes locales (Ley de Protección de Datos, LSSI, etc.).  
> **El autor no se hace responsable del mal uso.**