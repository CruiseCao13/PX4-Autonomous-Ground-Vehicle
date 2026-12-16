# System design

Source: 2025 undergraduate thesis, chapters 2–5 and 7. This document is a retrospective summary.

## Hardware and control architecture

| Component | Function |
|---|---|
| Ackermann chassis | Front-wheel steering and ground mobility |
| Pixhawk 6C / PX4 | Central control and navigation |
| Arduino UNO R3 | PWM signal adaptation between controller and motor driver |
| Brushed DC motor and driver | Propulsion |
| Steering servo | Front-wheel steering |
| Battery and power system | Electrical energy supply |
| GNSS receiver | Position estimate |
| Jumper T14 RC transmitter | Manual control and mode selection |
| QGroundControl / MAVLink | Mission planning, monitoring and ground-station communication |

## Integration sequence

1. Configure and flash PX4 firmware; connect the ground station.
2. Bind and calibrate RC inputs and map control channels.
3. Integrate propulsion, steering and power subsystems.
4. Investigate unexpected PWM output during power-up and introduce an Arduino intermediate stage.
5. Configure RC mode selection (the thesis describes a three-position/six-channel scheme).
6. Prepare waypoint missions in QGroundControl and perform field validation.
7. Explore PX4/ROS simulation as preliminary research.

## PWM adaptation

The thesis reports unintended motor movement when initial PWM signals were passed directly to the motor driver. The Arduino sketch sampled an analog input, counted above-threshold samples and generated a PWM output. The historical appendix is preserved separately. Its arithmetic, timing, output bounds and failsafe behaviour require engineering review before any hardware use. No safety certification is claimed.

## Navigation

The prototype followed uploaded waypoint missions and demonstrated return operation. GNSS uncertainty and limitations of the ground-vehicle adaptation contributed to poorer tracking at turns. No autonomous obstacle detection or production-grade navigation is claimed.

## Simulation

The thesis describes preliminary SITL and PX4/ROS/QGroundControl integration. Original simulation workspaces, exact firmware revision and configuration exports are unavailable.
