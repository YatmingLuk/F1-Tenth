# Fall 2026 · From one car to a shared track

[Project](../../README.md) · [Joint final report](2026-12-18-joint-final-journal.pdf) · [Evidence](../SHOWCASE_EVIDENCE.md) · [Version history](../../VERSION_RECORD.md)

## Team records

These are editorial summaries of the final presentation and journals. The original slide decks and individually signed reports have separate release requirements.

| Workstream | Primary record | Contribution |
| --- | --- | --- |
| [Perception](#why-the-map-changed) | Final sensing journal, pp. 2–8. Joint deck, slides 7–16 | LiDAR–IMU localization, velocity, spatial reference, integrity and monitoring |
| [Control](#what-the-radio-added) | Joint deck, slides 17–26, and Dec 3 link observations | Chassis integration, steering and motor interfaces, radio transport, tracking and delay compensation |
| [Planning](#how-the-planner-chose-a-path) | Joint deck, slides 27–36, and the rear workspace | Frenet paths, feasibility, scoring, decision logic and simulation |
| [Joint experiment](#the-two-vehicles-on-track) | Joint deck, slides 2–6 and 38–42, Dec 10 field record | Shared track, role integration, demonstration and analysis of limitations |

The sensing journal credits Yiming Lu and Chen Pin Jui. The control section credits 陳亦星 and 鄭瀚. The reviewed planning section does not identify a complete individual roster. The table attributes research topics without assigning individual authorship of shared code.

## Architecture across the semester

| Layer | December 10 integration | December 15 record |
| --- | --- | --- |
| Shared state | Session map, LiDAR–IMU pose, ESP-NOW and peer validity | The Chanky V2V source and five archived map assets match their December 10 copies. The console images show a newer session. |
| Chanky | Automatic initialization, dedicated VESC identity and lead supervision | Constant cruise during a pass and an inset preview. The team kept the common reference for radio progress. |
| Yahboom | Separate rear workspace for overtaking | Candidate scoring, lookup reuse, recovery, calibration, route assets and recording. |
| Interfaces | Shared-map display and diagnostics | Two [role-specific graphical consoles](../gui/README.md) connect the three teams’ outputs to the operator. |
| Validation | Field demonstration | Offline comparison, incomplete integration checks and two later rear-car field excerpts. |

## Contributions by workstream

Yiming Lu documented the sensing integration, Cartographer configuration and validation. The Chanky team developed lead behavior, vehicle integration and its console. The Yahboom team developed overtaking, recovery, calibration, the rear interface and recording. Both contributed to shared geometry, communication and field integration. See the [perception](../perception/README.md), [control](../control/README.md) and [planning](../planning/README.md) records for the research methods.

## Why the map changed

**Perception report.** One symptom looked like a software fault. The centerline generator failed with a NumPy and OpenCV binary incompatibility. Restoring compatible versions produced 500 points, but the line still missed the localized vehicle. A common frame name had concealed different map origins. In the November 6 comparison, the October grid started at (−3.73, −4.84) m and one converted map at (−4.40, −6.03) m.

<img src="../media/early_occupancy_map.jpg" width="250" alt="Earlier occupancy grid from October" />

*October occupancy grid. This is an early map, distinct from either December session.*

The team kept a Cartographer state, occupancy image, spatial metadata and centerline together. Loading a frozen trajectory preserved 1,011 historical nodes. Initialization used the reference node’s actual transform and sensor mounting geometry. Correcting a 0.10 m discrepancy between the synthetic world and map origins changed the evaluation frame. It did not improve the estimator itself.

![November 26 LiDAR endpoints compared with the older map](../media/lidar_map_comparison.jpg)

*143 stationary scans in 14.26 s. Persistent ranges had a median standard deviation of 3.53 mm, yet two fits were 2.85 m apart. Physical track changes mattered even with stable sensors.*

Motion estimates also needed a common convention. In manual checks the pose-derived signed speed spanned approximately −0.332 to +0.289 m/s. A separate push showed a VESC magnitude near 0.295 m/s with the opposite sign. The team identified low-speed suppression and a direction mismatch. Synchronization and drivetrain calibration remain open. The bridge obtains speed from odometry or VESC telemetry, while the pose-derived channels support a separate comparison.

[October motion record](2026-10-23-research-journal.md) · [Map origins](2026-11-06-research-journal.md) · [Frozen map and field study](2026-11-27-research-journal.md) · [Final sensing journal](2026-12-17-final-semester-journal.pdf)

## What the radio added

**Control report.** The group brought up the second chassis, connected the steering and motor interfaces, and tracked centerline targets with Pure Pursuit. Independent onboard computers meant that the two cars could share observations without sharing a single ROS graph. Two ESP32-C3 boards exchanged pose, heading and speed. The slides describe a 30 Hz state transmission target. The December 3 observation establishes reception in both directions but supplies no measured delivery-rate distribution.

<img src="../media/prediction.png" width="480" alt="Control group illustration of received position and motion during a message delay" />

*Control slide 22. The dashed and solid poses illustrate motion during message delay. This is an explanatory drawing.*

The receiver can project the last position forward using message age, speed and heading. The approximately 22 ms readings cannot calibrate that compensation without a definition of the timed interval. Progress along the track also depends on matching centerline IDs. The archived bridge suppresses the gap output on a known mismatch. The December 10 files have identical geometry but distinct raw-byte fingerprints. [Link record](2026-12-03-research-journal.pdf) · [File identity and gap behavior](2026-12-10-research-journal.md#forward-centerline-file-comparison)

## How the planner chose a path

**Planning report.** In track coordinates, s measures progress and d measures lateral displacement. The simulator replanned every 0.1 s and updated dynamics every 0.01 s. The planner checked five candidate paths against the walls and a predicted lead vehicle. It compared feasible paths on the same side, with switching hysteresis to discourage oscillation. The state machine could follow, pass, return or stop.

The scoring terms capture three competing objectives. Length penalizes detours. Risk increases when predicted clearance drops below the reference distance. Progress rewards gaining ground on the lead vehicle over a common horizon. In the example on slide 35, the native and conservative policies chose C5. The progress-oriented policy chose C1.

| Slide context | Length | Risk | Progress |
| --- | ---: | ---: | ---: |
| Historical replay, slide 36 | 0.20 | 0.50 | 0.30 |
| Conservative comparison, slide 34 | 0.10 | 0.75 | 0.15 |
| Progress-oriented version, slide 34 | 0.10 | 0.05 | 0.85 |

These dimensionless weights document separate presentation examples. The available evidence does not bind them to each December 13 episode or the December 10 successful run. The simulation summary records fewer successful passes and more collision episodes despite faster selection. The reported failures include stops followed by rear impacts, loss of trackable candidates along walls and unsuitable centerline smoothness. Raw episodes would be needed to estimate their frequencies. [Offline comparison](2026-12-15-research-journal.md#december-13-offline-comparison)

## The two vehicles on track

Chanky follows a reference route. Yahboom uses the lead state to decide whether to pass. In the December 15 Chanky experiment the optional inset shortened the path while the original centerline remained the reference for communication. Equal commanded speeds can therefore yield different progress along that reference.

The team reported an autonomous pass on December 10. The later field notes describe two other conditions. One almost stationary lead yielded five changes of order, including a startup event. Behind a moving lead the follower spent much of the 121 s trace in passing mode and never got ahead. A longer outside path and intermittent slowing are plausible explanations. Matching target speed, actual speed, rejected paths and synchronized trajectories would help distinguish them.

[Detailed results, including incomplete tests](2026-12-15-research-journal.md) · [Sources and missing records](../SHOWCASE_EVIDENCE.md)
