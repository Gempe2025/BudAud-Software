import re


def validate_mac_address(address):
	"""Validate a Bluetooth MAC address."""

	pattern = r"^([0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$"

	if not re.fullmatch(pattern, address):
		raise ValueError("Invalid Bluetooth MAC address")

	return address.upper()

def get_device_path(address, adapter="hci0"):
	"""Convert a Bluetooth MAC address into a BlueZ object path."""

	address =validate_mac_address(address)

	device_id = address.replace(":", "_")

	return f"/org/bluez/{adapter}/dev_{device_id}"

def get_battery_percentage(address, adapter="hci0"):
	"""Read the battery percentage exposed by BlueZ."""

	import dbus

	device_path = get_device_path(address, adapter)

	bus = dbus.SystemBus()

	device = bus.get_object(
		"org.bluez",
		device_path
	)

	properties = dbus.Interface(
		device,
		"org.freedesktop.DBus.Properties"
	)

	percentage = properties.Get(
		"org.bluez.Battery1",
		"Percentage"
	)

	return int(percentage)
