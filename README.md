# PX4 Autonomous Ground Vehicle

**Undergraduate final-year engineering project | Xihua University | May 2025**

Design and implementation of a PX4-based autonomous ground vehicle featuring Ackermann steering, waypoint navigation, embedded control and field testing. The prototype used Pixhawk 6C and integrated electric propulsion, steering, battery and electronic control systems, remote control and ground-station telemetry.

This is a retrospective technical archive assembled in December 2026 from the surviving 2025 thesis, not the original development repository.

## System architecture

```mermaid
flowchart LR
    RC[RC transmitter] --> PX4[Pixhawk 6C / PX4]
    GCS[QGroundControl] <-->|MAVLink| PX4
    GPS[GNSS receiver] --> PX4
    PX4 --> PWM[Arduino PWM adaptation]
    PWM --> MD[Motor driver]
    MD --> M[DC motor]
    PX4 --> S[Steering servo]
    B[Battery / power system] --> MD
    B --> PX4
```

Simplified retrospective architecture; not a wiring specification.

## Engineering scope

- PX4 firmware configuration, flashing and channel calibration.
- Integration of DC motor driver, steering servo and battery system.
- Arduino-based PWM adaptation addressing unintended startup motor motion.
- MAVLink ground-station communication and RC mode/channel mapping.
- QGroundControl waypoint mission configuration and autonomous cruising.
- Preliminary PX4/ROS simulation exploration.

## Experimental evidence

| Experiment | Historical thesis-reported result |
|---|---|
| Straight-line driving | 100 m test course; generally stable motion with minor deviations |
| GNSS positioning | Five test positions; approximately 1–2 m positioning error |
| Remote control | Stable operation over the available 160 m test distance |
| Manual obstacle manoeuvring | Operator-controlled figure-eight manoeuvre |
| Waypoint mission | Autonomous cruising and return demonstrated; larger turning deviations and intermittent steering |

These are historical thesis-reported observations, not independently reproduced results. Raw telemetry logs are unavailable. The 160 m result is a tested distance, not a measured maximum range. Manual obstacle manoeuvring is not autonomous obstacle detection.

## Repository contents

| Path | Contents |
|---|---|
| [docs/system-design.md](docs/system-design.md) | Technical design and integration |
| [docs/validation.md](docs/validation.md) | Field experiments and evidence limitations |
| [archive/arduino/pwm_adapter/pwm_adapter.ino](archive/arduino/pwm_adapter/pwm_adapter.ino) | Recovered historical Arduino sketch |
| [archive/mission/thesis-example.plan](archive/mission/thesis-example.plan) | Reconstructed historical QGroundControl mission |
| [data/waypoints.csv](data/waypoints.csv) | Six planned waypoints from the thesis |
| [analysis/plot_waypoints.py](analysis/plot_waypoints.py) | Reconstructed Python route visualisation |
| [docs/provenance.md](docs/provenance.md) | Archive provenance and limitations |

## Waypoint visualisation

```bash
python -m pip install -r requirements.txt
python analysis/plot_waypoints.py
```

The script plots planned waypoints, not the measured vehicle trajectory. It is a later reconstruction with corrected longitude scaling. This workflow has not yet been tested during archiving.

## Project status and limitations

The original firmware workspace, full ROS simulation project and raw logs are unavailable. Historical sketches and mission files are archival references only, not validated for deployment. Further development could include repeated GNSS trials, cross-track error analysis, improved failsafe logic and ground-vehicle control.

## 中文简介

本项目为西华大学新能源汽车工程专业本科毕业设计《基于 PX4 的无人车系统设计与实现》，于 2025 年 5 月完成。2026 年 12 月根据保留的论文资料重新整理本仓库，保留历史工程成果及其局限，后续可继续补充。

## Upstream projects

- [PX4 Autopilot](https://github.com/PX4/PX4-Autopilot)
- [QGroundControl](https://github.com/mavlink/qgroundcontrol)
- [MAVLink](https://mavlink.io/)
- [ROS 2](https://docs.ros.org/)

Third-party software retains its respective licenses.
