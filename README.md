# BudAud

**A lightweight Bluetooth earbud battery monitor for Linux.**

BudAud is an open-source Python application that reads Bluetooth earbud battery information through BlueZ and D-Bus.

Currently developed and tested with **Armor Buds 165** on Ubuntu Linux.

## Features

- Read Bluetooth earbud battery percentage.
- Communicate with BlueZ through D-Bus.
- Validate Bluetooth MAC addresses.
- Simple command-line interface.
- Automated tests using pytest.

## Requirements

- Linux with BlueZ Bluetooth stack.
- Python 3.10 or newer.
- Python D-Bus bindings (`python3-dbus`).
- A Bluetooth device that exposes battery information through BlueZ.

## Installation

Clone the repository:

```bash
git clone https://github.com/Gempe2025/budaud.git
cd BudAud
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install BudAud:

```bash
python -m pip install -e ".[dev]"
```

On Ubuntu, install the system D-Bus Python bindings if needed:

```bash
sudo apt install python3-dbus
```

The virtual environment must be able to access the system D-Bus bindings.

## Usage

Find your earbuds' Bluetooth MAC address, then run:

```bash
BudAud --device YOUR_MAC_ADDRESS
```

Example output:

```text
BudAud battery level: 70%
```

## Run tests

```bash
pytest
```

## Current development status

**Version:** 0.1.0

Current focus:
- Linux Bluetooth battery monitoring.
- BlueZ D-Bus integration.
- Command-line interface.

Planned improvements:
- Automatic Bluetooth device discovery.
- Connection status monitoring.
- Battery history.
- Desktop notifications.
- Graphical user interface.

## Compatibility

Currently designed for Linux systems using BlueZ.

Other operating systems are not supported yet.

## License

MIT License (see LICENSE file).

---

**BudAud — Keep an eye on your earbuds.**
## Author 
**DP** aka Gempe2025 creator and dev of BudAud
