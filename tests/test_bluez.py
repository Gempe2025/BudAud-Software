import pytest

from budaud.bluez import (
	validate_mac_address,
	get_device_path,
)

def test_valid_mac_address():
	result = validate_mac_address("AA:BB:CC:11:22:33")
	assert result == "AA:BB:CC:11:22:33"

def test_mac_address_uppercase():
	result = validate_mac_address("aa:bb:cc:11:22:33")
	assert result == "AA:BB:CC:11:22:33"

def test_invalid_mac_address():
	with pytest.raises(ValueError):
		validate_mac_address("invalid-address")

def test_device_path():
	result= get_device_path("AA:BB:CC:11:22:33")
	assert result =="/org/bluez/hci0/dev_AA_BB_CC_11_22_33"

