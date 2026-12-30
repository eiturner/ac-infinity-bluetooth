# AC Infinity Bluetooth for Home Assistant

A renamed copy of [hunterjm/ac-infinity-hacs](https://github.com/hunterjm/ac-infinity-hacs) v2.0.0 (commit dd1251d), by Jason Hunter, MIT licence.

## What is different

- The internal name is `ac_infinity_bluetooth` instead of `ac_infinity`, so it can run beside the cloud integration, [dalinicus/homeassistant-acinfinity](https://github.com/dalinicus/homeassistant-acinfinity).
- Cloudcom A1 temperature and humidity are read from the right place (`cloudcom_fix.py`).

## Install

In Home Assistant, add this repository to the Marketplace as a custom repository of type Integration, install it and restart. Set the Bluetooth adapter's scanning mode to active. Only one Bluetooth client can use a device at a time, so close the AC Infinity phone app.

## Tests

```
pip install -r requirements-ha-test.txt ac-infinity-ble==1.0.0 "pytest<10" "pytest-asyncio<2"
python -m pytest tests
python -m pytest tests_ha
```
