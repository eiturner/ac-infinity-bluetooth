"""Cloudcom A1 advertisement decoding."""

import asyncio
from types import SimpleNamespace

from ac_infinity_ble import ACInfinityController

from custom_components.ac_infinity_bluetooth import cloudcom_fix  # noqa: F401


def _read(data: bytes):
    async def run():
        controller = ACInfinityController(
            SimpleNamespace(address="00:11:22:33:44:55", name="test"),
            advertisement_data=SimpleNamespace(
                manufacturer_data={2306: data}, rssi=-60
            ),
        )
        return controller.temperature, controller.humidity

    return asyncio.run(run())


def test_cloudcom_readings_start_at_byte_15():
    data = bytes(6) + b"ABCDE" + bytes.fromhex("050F44001230EB") + bytes(9)
    assert _read(data) == (29.1, 23.5)


def test_controller_67_is_unchanged():
    data = bytearray(27)
    data[6:11] = b"ABCDE"
    data[12] = 1
    data[14:18] = (3445).to_bytes(2, "big") + (5427).to_bytes(2, "big")
    assert _read(bytes(data)) == (34.45, 54.27)
