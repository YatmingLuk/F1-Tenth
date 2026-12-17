# Control · From a second chassis to two-way telemetry

[Portfolio](../../README.md) · [Console diagnostics](../gui/README.md) · [Team source register](../research/2026-fall-technical-summary.md#team-records)

## Objective and contribution

The group integrated the second vehicle’s hardware and path tracking, then built a communication link so the following car could receive the lead car’s state. The engineering question was whether the vehicles could interpret each other’s motion while keeping control local to each chassis.

## How the system was tested

1. **Single-car checks.** The team assembled the chassis, checked remote steering and propulsion, then used a saved course and a smoothed centerline for autonomous tracking. Pure Pursuit turns the vehicle toward a point ahead on the route. Slide 18 reports indoor operation at 2.7 m/s without a wall impact. The presentation gives no trial count or tracking-error series for that observation.
2. **Radio integration.** Each Jetson connected to a USB ESP32-C3. The boards exchanged state directly over ESP-NOW while the two ROS 2 graphs remained separate. The December 3 test checked that each vehicle actually received packets from its peer.
3. **Shared state.** The bridge projects a local pose onto a centerline and transmits position, heading, speed and validity information. The receiver needs compatible map and track references before interpreting the peer’s progress. Agreement on map identity alone does not establish that both processes use identical centerline files.

## What delay compensation means

<img src="../media/prediction.png" width="460" alt="Control team's diagram of a received pose and the projected vehicle position during a delay" />

*Joint presentation, slide 22. The dashed pose illustrates the last observation. The solid pose is the projected position.*

The presentation approximates distance traveled during a delay as speed multiplied by elapsed time. Projecting this displacement along the reported heading estimates where the lead car could be now. That approximation assumes motion remains close to the reported speed and direction. Braking or turning can introduce prediction error. The [rear GUI](../gui/README.md) also smooths its peer marker between messages. Display smoothing and planner prediction serve different purposes.

## Evidence and interpretation

| Record | What it establishes |
| --- | --- |
| Joint deck, slides 19–22 | The group describes a 40 Hz scan stream and 30 Hz state transmission. The latter is a configured send rate. |
| [December 3 journal](../research/2026-12-03-research-journal.pdf) | Both boards received peer messages. Most observed timing readings were near 22 ms. Six upstream protocol and track checks passed. |
| [December 10 archive](../research/2026-12-10-research-journal.md#forward-centerline-file-comparison) | CRLF versus LF produced different 16-bit IDs across 500 equal XY rows. A known mismatch suppresses the longitudinal gap in the reviewed Chanky bridge. |
| [December 15 interfaces](../gui/README.md) | Chanky displays 10 Hz LiDAR and Yahboom 40 Hz. The two receivers show −63 and −62 dBm at different capture times. These are individual observations. |

The timing field in the December 3 record is unknown. A later GUI label for round-trip time cannot retrospectively identify it. The available material lacks synchronized transmission and reception timestamps, loss distributions, independent separation measurements and repeated runs under comparable radio conditions.

## Sources and ownership

The control section of the joint deck credits 陳亦星 and 鄭瀚 on slide 17. Slides 18–26 document the hardware, tracking and link. The [integration record](../../VERSION_RECORD.md) separates the upstream communication package from the later tracked Chanky source. The [bridge](../../src/car_v2v/car_v2v/bridge_node.py) provides peer data. The [planning team](../planning/README.md) studied the decision to pass.
