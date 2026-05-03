# bw_monitor_windows11

A lightweight Windows 11 command-line bandwidth monitor that reads live NIC throughput via Windows Performance Counters (`win32pdh`).

## Features

- Lists all available network interfaces
- Displays real-time download/upload speeds in Mbps
- Configurable sampling interval
- Single standalone `.exe` — no Python install required

## Requirements

**To run the exe:** Windows 11 (no dependencies needed)

**To run from source:**
```
pip install pywin32
```

**To build the exe:**
```
pip install pywin32 pyinstaller
pyinstaller --onefile --console bw_monitor.py
```
Output: `dist\bw_monitor.exe`

## Usage

**List available network interfaces:**
```
bw_monitor.exe --list-nics
```

**Monitor a specific NIC:**
```
bw_monitor.exe --nic "Intel[R] Ethernet Connection [14] I219-LM"
```

**Custom sampling interval (seconds):**
```
bw_monitor.exe --nic "Intel[R] Ethernet Connection [14] I219-LM" --interval 2
```

**From source:**
```
python bw_monitor.py --list-nics
python bw_monitor.py --nic "<nic name>" --interval 1
```

## Output

```
Time       | Download        | Upload
---------------------------------------------
14:32:01   |     45.23 Mbps |      1.87 Mbps
```

Press `Ctrl+C` to stop.

## Arguments

| Argument | Description | Default |
|---|---|---|
| `--list-nics` | Print all available NIC names and exit | — |
| `--nic` | NIC name to monitor (from `--list-nics`) | required |
| `--interval` | Sampling interval in seconds | `1.0` |
