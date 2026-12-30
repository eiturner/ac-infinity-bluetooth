"""Cloudcom A1 (type 15, version 5) readings start at byte 15, not 14.

ac-infinity-ble 1.0.0 reads them one byte early. Drop this once the library is fixed.
"""

from dataclasses import replace
import ac_infinity_ble.device as _device
from ac_infinity_ble.measurements import packed_sensor_values

_original = _device.parse_manufacturer_data


def _fixed(data):
    info = _original(data)
    if len(data) == 27 and data[12] == 15 and data[11] == 5:
        tmp, hum = packed_sensor_values(data[15:18])
        info = replace(info, tmp=tmp, hum=hum)
    return info


_device.parse_manufacturer_data = _fixed
