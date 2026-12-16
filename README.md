# PX4 Autonomous Ground Vehicle

**Undergraduate final-year engineering project | Xihua University | May 2025**

Design and implementation of a PX4-based autonomous ground vehicle featuring Ackermann steering, waypoint navigation, embedded control and field testing. The prototype used Pixhawk 6C and integrated electric propulsion, steering, battery and electronic control systems, remote control and ground-station telemetry.

This is a retrospective technical archive assembled in December 2026 from the surviving 2025 thesis, not the original development repository.

## Prototype and hardware integration

![Vehicle prototype](docs/images/IMG_3931.png)

*Figure 4-1 — Front and side views of the original vehicle prototype.*

![Integrated system](docs/images/IMG_3929.png)

*Figure 6-1 — Vehicle, ground control station and remote controller used in the experimental setup.*

## System architecture

![Original system topology](docs/images/IMG_3928.png)

*Figure 2-4 — Original overall system design from the 2025 thesis.*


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

## Embedded control

![PWM wiring](docs/images/IMG_3933.png)

*Figure 4-11 — Arduino PWM adaptation wiring.*

![PWM control flowchart](docs/images/IMG_3932.png)

*Figure 4-12 — PWM adaptation logic.*

## Experimental evidence

| Experiment | Historical thesis-reported result |
|---|---|
| Straight-line driving | 100 m test course; generally stable motion with minor deviations |
| GNSS positioning | Five test positions; approximately 1–2 m positioning error |
| Remote control | Stable operation over the available 160 m test distance |
| Manual obstacle manoeuvring | Operator-controlled figure-eight manoeuvre |
| Waypoint mission | Autonomous cruising and return demonstrated; larger turning deviations and intermittent steering |

These are historical thesis-reported observations, not independently reproduced results. Raw telemetry logs are unavailable. The 160 m result is a tested distance, not a measured maximum range. Manual obstacle manoeuvring is not autonomous obstacle detection.


![Planned and actual routes](docs/images/IMG_3934.png)

*Figure 6-10 — Historical route comparison: planned route in orange and actual route in red; raw trajectory logs are unavailable.*

![Field testing](docs/images/IMG_3926.png)

*Figure 6-11 — Original field-test photograph.*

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

![Planned waypoints](docs/images/IMG_3930.png)

*Figure 5-7 — Original planned waypoint visualisation, not measured vehicle telemetry.*


```bash
python -m pip install -r requirements.txt
python analysis/plot_waypoints.py
```

The script plots planned waypoints, not the measured vehicle trajectory. It is a later reconstruction with corrected longitude scaling. This workflow has not yet been tested during archiving.

## Project status and limitations

The original firmware workspace, full ROS simulation project and raw logs are unavailable. Historical sketches and mission files are archival references only, not validated for deployment. Further development could include repeated GNSS trials, cross-track error analysis, improved failsafe logic and ground-vehicle control.

## Proposed system improvements

![Proposed optimised topology](docs/images/IMG_3927.png)

*Figure 7-1 — Proposed optimised system architecture; not evidence of completed implementation.*

## 中文简介

本项目为西华大学新能源汽车工程专业本科毕业设计《基于 PX4 的无人车系统设计与实现》，于 2025 年 5 月完成。2026 年 12 月根据保留的论文资料重新整理本仓库，保留历史工程成果及其局限，后续可继续补充。

## Upstream projects

- [PX4 Autopilot](https://github.com/PX4/PX4-Autopilot)
- [QGroundControl](https://github.com/mavlink/qgroundcontrol)
- [MAVLink](https://mavlink.io/)
- [ROS 2](https://docs.ros.org/)

Third-party software retains its respective licenses.
