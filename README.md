# F1TENTH · Two-Car Autonomous Racing

**National Taiwan University · Department of Mechanical Engineering**

![ROS 2 Humble](docs/media/badge-ros.svg) ![Cartographer SLAM](docs/media/badge-slam.svg) ![ESP-NOW V2V](docs/media/badge-v2v.svg) ![Frenet planning](docs/media/badge-path.svg)

![The two F1TENTH cars on the indoor course](docs/media/cars.jpg)

[Demo](#real-world-demonstration) · [Results](#key-research-results) · [Architecture](#system-architecture) · [Consoles](#dual-vehicle-graphical-user-interface) · [Teams](#three-team-contributions) · [Archive](#repository-and-research-archive)

## Project Overview

**Can a faster car decide when to follow, where to pass and when to return to the racing line?** Three teams built a two-car experiment on an indoor track. Chanky set the pace. Yahboom used the lead car’s radio messages to predict its motion and compare alternative paths.

## Real-World Demonstration

On **December 10**, the team reported autonomous driving on both cars and a completed overtake. The final presentation describes Yahboom returning to the centerline without contact. A later moving-lead test exposed how hard it was to repeat that maneuver.

[![At 2× speed, the car marked in cyan closes the gap, passes on the outside and pulls ahead. Select for the full MP4.](docs/media/overtake-2x.webp)](docs/media/track-demo-39.mp4?raw=true)

*Watch the cyan marker. The trailing car takes the outside line, draws level and exits the bend ahead. This 2× replay shows 00:25.5–00:43.5 of the extended run.*

**Download the track demos** · [Short run · 0:30](docs/media/track-demo-38.mp4?raw=true) · [Extended run · 1:20](docs/media/track-demo-39.mp4?raw=true) · [Wide view · 1:36](docs/media/track-demo-42.mp4?raw=true)

The silent clips show the physical cars. The wide view includes a marked 4× segment. We could not match the recordings to specific runs or software versions. [Footage and sources](docs/SHOWCASE_EVIDENCE.md#track-footage)

[December 10 field record](docs/research/2026-12-10-research-journal.md) · [December 15 field excerpts](docs/research/2026-12-15-research-journal.md#yahboom-rear-car-experiment)

## Key Research Results

- **One shared track reference.** All 500 centerline coordinate pairs matched across the December 10 archives. Different line endings still produced different file IDs.
- **12 synthetic localization trials.** The study recorded 25,354 transforms. With an initial offset of 500 mm and 10°, final planar error was 11.44 mm in simulation.
- **132 planning episodes.** Selection time fell from 6.3 to 0.7 ms. The weighted planner completed fewer passes and recorded more collision episodes.

## System Architecture

![A shared map and ESP-NOW link connect two ROS 2 systems, each with a dedicated console and driving role](docs/media/vehicle-architecture.svg)

*Figure 1. Each Jetson runs its own ROS 2 graph and controls its own vehicle. The cars share a track reference and exchange state over ESP-NOW. The track, vehicle positions and candidate paths are schematic.*

### Key Features

- **Perception** combines LiDAR and IMU localization with a separate comparison of drivetrain and pose-derived speed.
- **Coordination** exchanges pose, speed and track progress along with validity flags so each car can interpret its peer’s state.
- **Two graphical consoles** bring the map, peer position, diagnostics and role-specific tools into a single view on each vehicle.

## Dual-Vehicle Graphical User Interface

The team moved from separate ROS 2 terminals to two integrated PyQt consoles. Operators could compare the local pose and peer marker against the centerline, inspect automatic relocalization and trace warnings in the same window.

| Chanky · Lead | Yahboom · Follower |
| :--- | :--- |
| [![Chanky console with sensor badges, shared map, pose comparison and log](docs/media/chanky-gui.png)](docs/media/chanky-gui.png) | [![Yahboom console with map assets, pose candidate, peer marker and diagnostic output](docs/media/yahboom-gui.png)](docs/media/yahboom-gui.png) |
| `car_console` | `car_gui` |

*December 15 · Select either screenshot for the full view. Dark bars hide workspace details, identifiers and operating settings.*

**Chanky** combines sensor rates, link health and pose quality with lead-route supervision. The green map badge agrees with the peer, yet the orange warning shows that the running lead process still references another map.

**Yahboom** brings together localization, monitoring, route assets and overtaking diagnostics. Its log distinguishes successful asset generation from pending validation.

[Explore both interfaces and their data sources](docs/gui/README.md)

## Three-Team Contributions

- **[Perception](docs/perception/README.md)** · Diagnosed frame errors, estimated motion, established the shared map and checked pose quality.
- **[Control](docs/control/README.md)** · Integrated chassis electronics, path tracking, bidirectional communication and delay compensation.
- **[Planning](docs/planning/README.md)** · Generated candidate paths, screened for collisions and compared overtaking policies.

The consoles and track demonstration brought all three streams together. [Team records and attribution](docs/research/2026-fall-technical-summary.md#team-records)

## Experimental Results

### From sensor checks to the track

- **[October sensor checks](docs/research/2026-10-01-research-journal.pdf)** · Chanky’s LiDAR recovered to about 10 Hz after removing a duplicate driver. The IMU ran at about 50 Hz.
- **[November static scan](docs/research/2026-11-27-research-journal.md)** · 232 of 546 endpoints fell in unknown regions of an older map. Two plausible fits were 2.85 m apart.
- **[December 3 radio test](docs/research/2026-12-03-research-journal.pdf)** · Both cars received messages. Most displayed readings were near 22 ms. The timing field was unspecified.
- **[December 10 relocalization](docs/research/2026-12-10-research-journal.md)** · The archive reports a 0.99 scan agreement score. Physical position error remains unmeasured.
- **[December 15 field excerpts](docs/research/2026-12-15-research-journal.md)** · Five changes of order in 93 s with a nearly stationary lead, one during startup. **Zero passes in 121 s** behind a lead moving at about 0.65 m/s.

### Faster selection, fewer passes

![Earlier and weighted policy results. Time fell from 6.3 to 0.7 ms, passes from 10 to 4, and collision episodes rose from 10 to 14.](docs/media/planning-comparison.svg)

*Figure 2. Offline planning results across 132 episodes. Each successful pass counts as one event. An episode counts once even if it includes multiple collisions.*

Without the episode ledger, we cannot calculate a paired success rate or establish why the outcomes changed.

[Planning analysis](docs/planning/README.md) · [Reported totals](docs/research/evidence/2026-12-13-reported-simulation-summary.csv)

## Research Timeline

- **October** · Restored sensor streams, compared two speed estimates and assembled the second car.
- **November** · Diagnosed map mismatch, tested frozen-map initialization and moved passing decisions from simulation into ROS 2.
- **December 3–10** · Verified bidirectional reception, brought shared-map monitoring into the field and demonstrated autonomous driving and overtaking.
- **December 13–15** · Compared planners offline and documented both final consoles, including lead-route previews and rear-car planning diagnostics.
- **December 17** · Consolidated the technical record and distinguished the demonstration from the later software snapshots.

## Repository and Research Archive

This repository contains the [Chanky workspace](src/car_lead/README.md). The [Yahboom workspace](https://github.com/satellist/20261215__car_final/tree/3330b670845c1ffbf5ada0e94e7f6cc66ab56bad/20261210_car/f1tenth-main) remains separate.

- [Ten weekly journals and patches](docs/research/README.md) · [Final Semester Research Journal](docs/research/2026-12-17-final-semester-journal.pdf)
- [Team synthesis](docs/research/2026-fall-technical-summary.md) · [Data, tests and media](docs/SHOWCASE_EVIDENCE.md) · [Checksums](docs/research/evidence/manifest.csv)
- [Version record](VERSION_RECORD.md) · [Changelog](CHANGELOG.md) · [Release notes draft](docs/releases/v1.0.0-fall2026.md)
- [Engineering diagram](docs/assets/f1tenth-architecture.png) · [Lab operations](docs/OPERATIONS.md) · [Original engineering README](https://github.com/YatmingLuk/F1-Tenth/blob/a88f51e0521eefe687f385516ef5567198722ed1/README.md)

## Contributors

- **Perception** · Yiming Lu and Chen Pin Jui. Yiming Lu also documented the LiDAR–IMU integration, Cartographer configuration and validation in this repository.
- **Control** · 陳亦星 and 鄭瀚.
- **Planning** · F1TENTH planning team.

The three teams jointly integrated and demonstrated the vehicles. The source materials identify the planning group collectively.

## Limitations

The project lacks independent pose and speed ground truth, a measured radio loss distribution and enough matched trials to establish passing reliability. The team has yet to identify the exact software revisions used in the successful run. The December 15 screenshots document the interfaces at that time. They cannot verify the deployment used on December 10.

[Back to overview](#project-overview)
