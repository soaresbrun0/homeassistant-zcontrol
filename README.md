# homeassistant-zcontrol

A Home Assistant custom integration for ZControl® devices, built on the
[pyzctrl](https://github.com/soaresbrun0/pyzctrl) library. It polls the
device's local status page over your LAN — no cloud involved.

Currently supported: **Aquanot® Fit 508** battery backup sump pump controller.

## Installation (HACS)

1. In HACS, go to **Integrations → ⋮ → Custom repositories**.
2. Add `https://github.com/soaresbrun0/homeassistant-zcontrol` as an
   **Integration** repository.
3. Install **ZControl®** from HACS, then restart Home Assistant.
4. Go to **Settings → Devices & Services → Add Integration → ZControl®**.

Manual install also works: copy `custom_components/zcontrol` into your
Home Assistant `custom_components` directory and restart.

## Configuration

The config flow asks for:

- **Device Model** — currently only the Aquanot® Fit 508.
- **URL** — the device's local address, e.g. `http://192.168.1.50`.
- **Timeout** — HTTP timeout in seconds (default 10, minimum 5).
- **Scan Interval** — poll interval in seconds (default 5, minimum 1).

Scan interval and timeout can be changed later from the integration's
**Configure** (options) menu, without deleting and re-adding the entry.

## Why the 5-second poll is deliberate

The Fit 508 is a safety device: it watches a sump pump and a battery
backup. The poll interval is detection latency for a high-water or pump
fault alarm — a 60-second poll would mean up to a minute before Home
Assistant learns the basement is flooding. The poll is one tiny XML GET
over the LAN, so the load on the device and the network is negligible.

## Entities exposed

For the Aquanot® Fit 508:

### Sensors

- **System Uptime** — device uptime.
- **Battery Voltage / Battery Current** — backup battery readings.
- **Float Activation Count** — per float, how many times it has tripped.
- **Pump Current / Pump Runtime** — DC pump readings.

### Binary sensors

- **Self-Test** — whether a self-test is running.
- **Primary Power** — whether the device has AC power.
- **Battery Charging / Battery Presence / Battery Condition** — backup
  battery state.
- **Float / Float Presence / Float All-Time Presence / Float Condition** —
  per float (operational and high-water): whether it is active, whether it
  is currently detected, whether it has ever been detected, and whether it
  is malfunctioning.
- **Pump / Pump Airlock** — whether the DC pump is running and whether an
  airlock was detected.

Binary sensors report **unknown** (not off) when the device stops reporting
a value, so a missing reading never looks like "everything is fine".
