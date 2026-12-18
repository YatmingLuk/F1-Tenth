<h1 align="center"><a href="https://yatmingluk.github.io/F1-Tenth/"><img src="docs/media/banner.svg" width="100%" alt="F1TENTH · Two-Car Autonomous Racing. SOLab, Department of Mechanical Engineering, National Taiwan University."></a></h1>

<div align="center">

Yiming Lu, Kai-Sheng Wei, Han Zheng, Yi-Hsing Chen, Chen-Shuo Hsu, Yun Hung, Chen Pin Jui

**[Project page](https://yatmingluk.github.io/F1-Tenth/)** · [Demo](#demonstration) · [Results](#key-results) · [System](#system) · [Consoles](#consoles) · [Field record](#field-record) · [Run it](#build-and-run) · [Archive](#research-archive)

[![Release v1.0.0-fall2026](docs/media/badge-release.svg)](https://github.com/YatmingLuk/F1-Tenth/releases/tag/v1.0.0-fall2026) ![ROS 2 Humble](docs/media/badge-ros.svg) ![Cartographer SLAM](docs/media/badge-slam.svg) ![ESP-NOW V2V](docs/media/badge-v2v.svg) ![Frenet planning](docs/media/badge-path.svg)

</div>

**Can a faster car decide when to follow, where to pass and when to return to the racing line?** Three teams built a two-car experiment on an indoor track. Chanky set the pace. Yahboom used the lead car’s radio messages to predict its motion and compare alternative paths.

## Demonstration

[![At 2× speed, the car marked in cyan closes the gap, passes on the outside and pulls ahead. Select for the full MP4.](docs/media/outside-pass.webp)](docs/media/track-demo-39.mp4?raw=true)

**Outside pass.** *The car marked in cyan takes the lead (00:25.5–00:43.5, 2× speed).*

On **December 10**, the team reported autonomous driving on both cars and a completed overtake. The final presentation describes Yahboom returning to the centerline without contact. A later moving-lead test exposed how hard it was to repeat that maneuver.

**Download the track demos** · [Short run · 0:30](docs/media/track-demo-38.mp4?raw=true) · [Extended run · 1:20](docs/media/track-demo-39.mp4?raw=true) · [Wide view · 1:36](docs/media/track-demo-42.mp4?raw=true)

The silent clips show the physical cars. The wide view includes a marked 4× segment. We could not match the recordings to specific runs or software versions. [Footage and sources](docs/SHOWCASE_EVIDENCE.md#track-footage)

[December 10 field record](docs/research/2026-12-10-research-journal.md) · [December 15 field excerpts](docs/research/2026-12-15-research-journal.md#yahboom-rear-car-experiment)

## Key Results

| One shared track reference | 12 synthetic localization trials | 132 planning episodes |
| :---: | :---: | :---: |
| **500 of 500**<br>centerline coordinate pairs matched | **11.44 mm**<br>final planar error in simulation | **6.3 → 0.7 ms**<br>path selection time |
| Compared across the December 10 archives. Different line endings still produced different file IDs. | The study recorded 25,354 transforms. The initial offset was 500 mm and 10°. | The weighted planner completed fewer passes and recorded more collision episodes. |

![Earlier and weighted policy results. Time fell from 6.3 to 0.7 ms, passes from 10 to 4, and collision episodes rose from 10 to 14.](docs/media/planning-comparison.svg)

*Figure 1. Offline planning results across 132 episodes. Each successful pass counts as one event. An episode counts once even if it includes multiple collisions.*

Without the episode ledger, we cannot calculate a paired success rate or establish why the outcomes changed.

[Planning analysis](docs/planning/README.md) · [Reported totals](docs/research/evidence/2026-12-13-reported-simulation-summary.csv)

## System

![A shared map and ESP-NOW link connect two ROS 2 systems, each with a dedicated console and driving role](docs/media/vehicle-architecture.svg)

*Figure 2. Each Jetson runs its own ROS 2 graph and controls its own vehicle. The cars share a track reference and exchange state over ESP-NOW. The track, vehicle positions and candidate paths are schematic.*

### Key Features

- **Perception** combines LiDAR and IMU localization with a separate comparison of drivetrain and pose-derived speed.
- **Coordination** exchanges pose, speed and track progress along with validity flags so each car can interpret its peer’s state.
- **Two graphical consoles** bring the map, peer position, diagnostics and role-specific tools into a single view on each vehicle.

| [Perception](docs/perception/README.md) | [Control](docs/control/README.md) | [Planning](docs/planning/README.md) |
| :--- | :--- | :--- |
| <img src="docs/media/lidar_map_comparison.jpg" width="250" alt="November 26 LiDAR endpoints compared with the older map"> | <img src="docs/media/prediction.png" width="250" alt="Control team’s diagram of a received pose and the projected vehicle position during a delay"> | <img src="docs/media/candidate-paths.svg" width="250" alt="Schematic of five candidate paths, C1 to C5, from the following car past the lead car, with the outer left path C5 selected"> |
| Diagnosed frame errors, estimated motion, established the shared map and checked pose quality. | Integrated chassis electronics, path tracking, bidirectional communication and delay compensation. | Generated candidate paths, screened for collisions and compared overtaking policies. |

*Left: November 26 LiDAR endpoints compared with the older map. Center: joint presentation, slide 22. The dashed pose illustrates the last observation. The solid pose is the projected position. Right: five candidate paths in the simulator, with C5 selected on the left of the lead car. Schematic redrawn from slide 28, as in the final report.*

The consoles and track demonstration brought all three streams together. [Team records and attribution](docs/research/2026-fall-technical-summary.md#team-records)

## Consoles

The team moved from separate ROS 2 terminals to two integrated PyQt consoles. Operators could compare the local pose and peer marker against the centerline, inspect automatic relocalization and trace warnings in the same window.

| Chanky · Lead | Yahboom · Follower |
| :--- | :--- |
| [![Chanky console with sensor badges, shared map, pose comparison and log](docs/media/chanky-gui.png)](docs/media/chanky-gui.png) | [![Yahboom console with map assets, pose candidate, peer marker and diagnostic output](docs/media/yahboom-gui.png)](docs/media/yahboom-gui.png) |
| `car_console` | `car_gui` |

*December 15 · Select either screenshot for the full view. Dark bars hide workspace details, identifiers and operating settings.*

**Chanky** combines sensor rates, link health and pose quality with lead-route supervision. The green map badge agrees with the peer, yet the orange warning shows that the running lead process still references another map.

**Yahboom** brings together localization, monitoring, route assets and overtaking diagnostics. Its log distinguishes successful asset generation from pending validation.

[Explore both interfaces and their data sources](docs/gui/README.md)

## Field Record

- **[October sensor checks](docs/research/2026-10-01-research-journal.pdf)** · Chanky’s LiDAR recovered to about 10 Hz after removing a duplicate driver. The IMU ran at about 50 Hz.
- **[November static scan](docs/research/2026-11-27-research-journal.md)** · 232 of 546 endpoints fell in unknown regions of an older map. Two plausible fits were 2.85 m apart.
- **[December 3 radio test](docs/research/2026-12-03-research-journal.pdf)** · Both cars received messages. Most displayed readings were near 22 ms. The timing field was unspecified.
- **[December 10 relocalization](docs/research/2026-12-10-research-journal.md)** · The archive reports a 0.99 scan agreement score. Physical position error remains unmeasured.
- **[December 15 field excerpts](docs/research/2026-12-15-research-journal.md)** · Five changes of order in 93 s with a nearly stationary lead, one during startup. **Zero passes in 121 s** behind a lead moving at about 0.65 m/s.

<details>
<summary><b>Research timeline</b></summary>

<br>

| Period | Milestone |
| :--- | :--- |
| **October** | Restored sensor streams, compared two speed estimates and assembled the second car. |
| **November** | Diagnosed map mismatch, tested frozen-map initialization and moved passing decisions from simulation into ROS 2. |
| **December&nbsp;3–&#8288;10** | Verified bidirectional reception, brought shared-map monitoring into the field and demonstrated autonomous driving and overtaking. |
| **December&nbsp;13–&#8288;15** | Compared planners offline and documented both final consoles, including lead-route previews and rear-car planning diagnostics. |
| **December&nbsp;17** | Consolidated the technical record and distinguished the demonstration from the later software snapshots. |
| **December&nbsp;18** | Published the joint final report on perception, control, planning and the track experiment. |

</details>

## Build and Run

The launcher expects ROS 2 Humble, PyQt5, pyserial and a display on the vehicle computer.

```bash
./start_console.sh --build   # colcon build, then ros2 run car_console car_console
```

[Console guide](src/car_console/README.md) (Traditional Chinese) · [Step-by-step lab operations](docs/OPERATIONS.md)

<details>
<summary><b>ROS 2 packages in this workspace</b></summary>

<br>

| Package | Role |
| :--- | :--- |
| [`car_console`](src/car_console) | PyQt console that starts the sensors, localizes on the shared map and opens the two-car link. It launches existing programs and holds no control logic. |
| [`car_lead`](src/car_lead) | Safety arbitration and two-car coordination for the lead car: enable switch, watchdog, speed policy and status broadcast. |
| [`car_relocalize`](src/car_relocalize) | Global relocalization from a single LiDAR scan, handed to Cartographer as the starting pose. |
| [`car_v2v`](src/car_v2v) | ESP32-C3 and ESP-NOW link carrying position, speed, track progress and overtaking negotiation state. |
| [`car_control`](src/car_control) | Waypoint logging, Pure Pursuit path tracking and an Ackermann-to-VESC bridge. |
| [`map_to_centerline`](src/map_to_centerline) | Centerline extraction from an occupancy map and waypoint export. |
| [`vehicle_state_estimator`](src/vehicle_state_estimator) | Planar vehicle motion estimated from Cartographer TF poses. |
| [`my_cartographer_config`](src/my_cartographer_config) | Cartographer 2D mapping and frozen-map localization configuration for the Hokuyo sensor. |
| [`my_robot_bringup`](src/my_robot_bringup) | Launch files for the VESC driver, Hokuyo scanner and static transforms. |
| [`vesc`](src/vesc) | Third-party VESC driver suite from the F1TENTH Foundation under BSD 3-Clause. |
| [`transport_drivers`](src/transport_drivers) | Third-party ROS 2 transport drivers under Apache License 2.0. |

</details>

## Research Archive

This repository contains the [Chanky workspace](src/car_lead/README.md). The [Yahboom workspace](https://github.com/satellist/20261215__car_final/tree/3330b670845c1ffbf5ada0e94e7f6cc66ab56bad/20261210_car/f1tenth-main) remains separate.

| Record | Contents |
| :--- | :--- |
| **Journals** | [Ten weekly journals and patches](docs/research/README.md) · [Final project report](docs/research/joint-final-journal.pdf) · [Sensing team journal](docs/research/2026-12-17-final-semester-journal.pdf) |
| **Evidence** | [Team synthesis](docs/research/2026-fall-technical-summary.md) · [Data, tests and media](docs/SHOWCASE_EVIDENCE.md) · [Checksums](docs/research/evidence/manifest.csv) |
| **Versions** | [Version record](VERSION_RECORD.md) · [Changelog](CHANGELOG.md) · [Release notes](docs/releases/v1.0.0-fall2026.md) · [Licensing and reuse](LICENSE.md) |
| **Engineering** | [Engineering diagram](docs/assets/f1tenth-architecture.png) · [Lab operations](docs/OPERATIONS.md) · [Original engineering README](https://github.com/YatmingLuk/F1-Tenth/blob/a88f51e0521eefe687f385516ef5567198722ed1/README.md) |

## Limitations

The project lacks independent pose and speed ground truth, a measured radio loss distribution and enough matched trials to establish passing reliability. The team has yet to identify the exact software revisions used in the successful run. The December 15 screenshots document the interfaces at that time. They cannot verify the deployment used on December 10.

## Credits

SOLab, Department of Mechanical Engineering, National Taiwan University
