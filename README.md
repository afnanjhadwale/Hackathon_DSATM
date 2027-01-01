[![AgroSmart station · DSATM   /   ESP32   /   TELEGRAM](docs/portfolio/banner.svg)](https://afnanjhadwale.github.io/#note-6)

[![ESP32 build](https://github.com/afnanjhadwale/Hackathon_DSATM/actions/workflows/firmware.yml/badge.svg?branch=main)](https://github.com/afnanjhadwale/Hackathon_DSATM/actions/workflows/firmware.yml)

[Project notes](https://afnanjhadwale.github.io/#note-6) · [Virtual lab](https://afnanjhadwale.github.io/#lab) · [Portfolio](https://afnanjhadwale.github.io/) · [ESP32 build](.github/workflows/firmware.yml)

# AgroSmart · DSATM Hackathon 2025

**Top 4 of 164 teams** · [Compare the three AgroSmart prototypes](https://afnanjhadwale.github.io/#note-6)

One ESP32 hosts a dashboard, reads the soil and tank sensors and runs a timed pump controller. It stores a farmer profile in flash. The water budget in this version uses programmed rules.

**Team** · Afnan Jhadwale, Abhishek R, Darshan and Prajwal

```mermaid
flowchart LR
  Inputs[DHT11, soil and tank] --> ESP[ESP32]
  ESP <--> Flash[Preferences]
  ESP --> Relay[Pump relay]
  ESP <--> Web[Local dashboard]
  Weather[Weather service] --> ESP
  ESP <--> Bot[Telegram]
```

## Start with the code

Use [main.c](main.c) as `local-build/station/station.ino`. The sketch reads DHT11 on GPIO 4, soil on 34, ultrasonic trigger on 5 and echo on 18. The active-high relay output uses GPIO 16.

## Build with local settings

The files use Arduino C++ despite their historical `.c` extensions. Make a separate Arduino sketch folder for each board and copy the corresponding source into a matching `.ino` file. Keep the original files outside those build folders.

1. Copy [secrets.example.h](secrets.example.h) to `secrets.h` beside each sketch. Fill in only the values that board uses. Keep local sketch copies inside the ignored `local-build/` folder.
2. Select **ESP32 Dev Module** in the Arduino IDE. Install DHT sensor library, Adafruit Unified Sensor, ArduinoJson 6 and UniversalTelegramBot. See [the automated build](.github/workflows/firmware.yml) for the exact staging steps.
3. Compile with the load disconnected. Use a private test network. Check readings in the serial console before connecting any actuator.

The HTTP controls are a prototype. Keep network access restricted. The bot accepts incoming chat commands without an operator allowlist, so leave it unconfigured until you have added access checks. The automated build uses placeholders and does not exercise any hardware.

## Trace a session

| Goal | Entry point | Expected behavior |
| --- | --- | --- |
| Observe | `GET /api/data` | The dashboard reads sensor data from the device. |
| Remember a profile | [Preferences writes](main.c#L952-L973) | Settings are written to flash and loaded on subsequent starts. |
| Inspect a watering cycle | [Control loop](main.c#L344-L372) | A low tank or elapsed duration can stop the run. |
| Read bot commands | [Message handling](main.c#L409-L488) | Commands include `/sensors`, `/water` and `/alerts`. |

<details>
<summary>HTTP routes and Telegram commands</summary>

| Purpose | Local HTTP | Telegram |
| --- | --- | --- |
| Read status | `GET /api/data` | `/sensors`, `/water`, `/alerts` |
| Profile | `GET /api/profile_data`, `POST /api/profile` | `/ai`, `/fertilizer` for recommendations |
| Control | `POST /api/auto`, `POST /api/pump/on`, `POST /api/pump/off` | `/auto`, `/manual`, `/pumpon`, `/pumpoff` |

See [the handler](main.c#L409-L490) for command behavior. The firmware can actuate a real relay. Use an isolated bench setup for tests.

</details>

If the page loads without readings, inspect the JSON endpoint and sensor wiring. Verify tank calibration for your container. The sketch estimates volume from dimensions and flow from a configured rate.

[Compare the three designs](https://afnanjhadwale.github.io/#note-6) · [Later ESP32 and Flask project](https://github.com/afnanjhadwale/Major_project)

MIT License · Copyright 2025 Afnan Jhadwale, Abhishek R, Darshan and Prajwal
