# F1Tenth Autonomous Racing Platform

This repository contains our ROS 2 F1Tenth vehicle stack for localization, mapping,
trajectory generation, vehicle control, and autonomous-racing experiments. Cartographer uses
the VESC IMU and Hokuyo LiDAR to publish vehicle pose and an occupancy grid for RViz 2.
On December 10, the team used a common master map and centerline, demonstrated automatic
global relocalization and ESP-NOW communication, and reported successful autonomous driving
on both vehicles and an on-track overtake. See the [December 10 research record](#december-10-two-vehicle-integration).

## Fall 2026 research outcomes

The team integrated LiDAR–IMU localization, frozen maps and centerlines, and ESP-NOW peer
state across two F1TENTH vehicles. The December 10 research journal records autonomous
driving on both cars and an on-track overtake. In the later December 15 Yahboom report,
the rear car passed an almost stationary lead car and recorded zero passes in the
representative moving-lead segment. In the December 13 offline comparison, the weighted
policy reduced reported path selection time from 6.3 to 0.7 ms. Successful overtakes fell
from 10 to 4 and episodes with collisions rose from 10 to 14.

The semester record identifies the source snapshots and evidence available for each result.
[Fall technical summary](docs/research/2026-fall-technical-summary.md) ·
[December 15 research record](docs/research/2026-12-15-research-journal.md) ·
[Version record](VERSION_RECORD.md) · [Changelog](CHANGELOG.md)

## LiDAR-IMU localization

- VESC IMU published as `sensor_msgs/msg/Imu` on `/sensors/imu/raw` at approximately 50 Hz.
- Hokuyo LiDAR published as `sensor_msgs/msg/LaserScan` on `/scan` at approximately 10 Hz.
- Static transforms connect `base_link` to the `imu` and `laser` sensor frames.
- Cartographer consumes both sensor streams and publishes `map -> odom -> base_link` TF (the composed transform gives vehicle pose).
- The occupancy grid is published on `/map` at 1 Hz for real-time RViz 2 visualization.
- VESC acceleration and angular velocity are converted to ROS-standard units: m/s^2 and rad/s.
- VESC odometry applies a configurable `speed_deadband` of `0.05 m/s`; set it to `0.0` for low-speed comparison runs.
- The VESC launch file accepts a `port` override so the vehicle can use a stable `/dev/serial/by-id/...` device path.

The implementation details and validation results are documented in
[LiDAR-IMU Cartographer integration](docs/IMU_LIDAR_CARTOGRAPHER.md).

## System architecture

![F1TENTH ROS 2 architecture showing sensing, planning, vehicle control, and the lab overtaking path](docs/assets/f1tenth-architecture.png)

The schematic shows the expected flow from LiDAR–IMU localization and waypoint generation
through pure pursuit to VESC control. The dashed connector marks the lab overtaking path.
The current sensor, localization, low-speed odometry, USB-identification, and
Cartographer-derived motion-estimation changes were validated on the physical vehicle under
Linux. The current estimator also projects map-frame velocity onto the vehicle body axis to
publish signed forward speed. Synchronized VESC calibration and validation against an
independent speed reference remain follow-up work.

On November 6, a debug test traced the distant Pure Pursuit target to a centerline from a
different mapping session. On November 13, the team confirmed the centerline and localized
pose used the same map origin and orientation and overlaid the same track region. The
[map workflow](docs/OPERATIONS.md#5-save-a-same-session-map) ties saved map files and
centerline generation to the state used for localization. The [November 13 technical note](docs/research/2026-11-13-research-journal.md)
records the preliminary design for sharing localization and speed between two vehicles.

One vehicle creates the master map for a field session. Both vehicles use the same map version
and frozen PBStream to establish their common `map` frame. The PGM/YAML pair and centerline
come from that same state. See the [field mapping procedure](docs/OPERATIONS.md#prepare-the-field-master-map)
and [frozen-map launch and pose initialization](docs/OPERATIONS.md#load-and-check-a-frozen-map).

### Localization data flow

```mermaid
flowchart LR
    USB[VESC USB device] --> DRIVER[vesc_driver_node]
    DRIVER -->|/sensors/imu/raw| CARTO[Cartographer]
    DRIVER -->|/sensors/core| ODOM[Optional vesc_to_odom_node]
    HOKUYO[One urg_node_driver] -->|/scan| CARTO
    TF[Static TF: base_link to imu/laser] --> CARTO
    ODOM -->|/vesc/odom, publish_tf=false| COMPARE[Velocity comparison]
    CARTO -->|map to base_link pose| STATE[vehicle_state_estimator]
    STATE -->|speed, vx, vy, direction, heading, forward speed| MOTION[Motion topics]
    CARTO -->|/map| RVIZ[RViz 2]
    CARTO -->|map to odom to base_link TF| RVIZ
```

### Runtime ownership and configuration

| Component | Current responsibility |
| --- | --- |
| `vesc_driver_node` | Started by `robot.launch.py` by default; opens the configured VESC USB device and publishes `/sensors/core` and ROS-unit IMU data on `/sensors/imu/raw` |
| `urg_node_driver` | Runs once through `robot.launch.py` and publishes `/scan` at approximately 10 Hz |
| Static TF publishers | Publish `base_link -> imu` and `base_link -> laser` |
| Cartographer | Consumes `/scan` and `/sensors/imu/raw` and owns the dynamic `map -> odom -> base_link` transform |
| `cartographer_velocity` | Differentiates `map -> base_link` over a 1.0 s window and publishes speed, map-frame velocity components, movement direction, heading, and signed forward speed |
| `vesc_to_odom_node` | Optional comparison source; uses configurable `speed_deadband` and must run with `publish_tf:=false` beside Cartographer |

### Two-vehicle communication

The two Jetsons exchange vehicle state through USB-connected ESP32-C3 boards using
ESP-NOW. Each Jetson runs its own ROS graph on a distinct `ROS_DOMAIN_ID`. The
`v2v_bridge` reads the local `map -> base_link` pose and optional wheel odometry,
projects the pose onto a shared centerline, and publishes the received vehicle state
and link health under `/v2v/*`. Start the bridge separately when running two-vehicle
experiments. Overtaking decisions and actuation remain outside this bridge.

See [V2V bringup and validation](docs/OPERATIONS.md#8-bring-up-two-vehicle-communication).

### December 10 two-vehicle integration

| Layer | Field integration |
| --- | --- |
| Common map | Both cars localized in the same frozen Cartographer map and used corresponding centerlines. The archived PBStream, PGM, YAML, and reverse centerline are byte-identical. All 500 forward-centerline coordinate pairs match after parsing. |
| Perception and motion | Hokuyo LiDAR and VESC IMU feed Cartographer. The automatic global relocalizer initializes pose from a scan and the occupancy grid. The motion estimator publishes speed and heading from Cartographer TF. This update fixes a startup error caused by the inherited read-only `Node.publishers` property. |
| V2V and console | Each car has its own ROS graph and exchanges state through ESP32-C3 boards over ESP-NOW. The lab console displays local and peer state, link health, and pose validity. The lab bridge temporarily withholds its pose-valid flag after a localization jump. |
| Vehicle roles | Chanky led and followed the shared centerline. Yahboom planned and performed the overtake. Each car's role-specific behavior ran in its own workspace. |

The December 10 chanky snapshot supplies the updated V2V bridge, console, automatic
relocalizer, lead-vehicle package, and stable VESC device setting. The V2V package is tracked
directly under `src/car_v2v`. Yahboom runs its overtaking package in a separate workspace.
See the [technical note](docs/research/2026-12-10-research-journal.md) for source provenance,
field results, and open validation questions.

### Semester-end vehicle roles

| Workstream | End-of-semester contributions |
| --- | --- |
| Chanky lead car | Published lead supervision, console, VESC configuration, and global relocalization. The December 15 reference adds a constant-cruise experiment and an optional route inset with geometry checks. |
| Yahboom rear car | Separate overtaking workspace with candidate selection, vehicle calibration, recovery, rear console, and ROS bag recording. The final reference records the stationary and moving lead-car cases. |
| Shared system | Frozen-map and centerline identity, bidirectional V2V, and a common pose reference for the two roles. The lead inset uses the shared reference for V2V. |

The architecture diagram above depicts the published baseline and the lab overtaking path.
The December 15 code remains in the corresponding reference snapshots pending supervisor review.
[Source versions](VERSION_RECORD.md) · [Architecture comparison](docs/research/2026-fall-technical-summary.md#architecture-across-the-semester)

## Repository layout

| Path | Purpose |
| --- | --- |
| `src/vesc` | VESC driver, messages, and Ackermann bridge |
| `src/my_robot_bringup` | Configurable VESC and Hokuyo launch and static sensor transforms |
| `src/my_cartographer_config` | Cartographer mapping and frozen-map launches, 2D configurations, and offline pose initialization |
| `src/vehicle_state_estimator` | Cartographer pose-derived speed, velocity components, movement direction, heading, and signed forward speed |
| `src/car_control` | Drive bridge, waypoint logging, and pure pursuit |
| `src/car_v2v` | December 10 ROS 2 bridge, pose diagnostics, shared-map transfer, ESP32-C3 firmware, and link test |
| `src/car_console` | PyQt console for localization, link diagnostics, and lead-vehicle status and controls |
| `src/car_relocalize` | Scan-based global initialization on a frozen Cartographer map |
| `src/car_lead` | Chanky lead-vehicle supervision and ROS drive bridge |
| `src/map_to_centerline` | Centerline extraction from a saved map |
| `docs/OPERATIONS.md` | Build, launch, validation, mapping, and driving commands |
| `docs/IMU_LIDAR_CARTOGRAPHER.md` | Sensor-fusion changes, rationale, results, and limits |
| `docs/research` | Weekly research journals, original PDFs, and code-diff archive |

## Requirements

- Ubuntu with ROS 2 Humble
- Cartographer ROS
- Hokuyo `urg_node`
- `tf2_ros`, `sensor_msgs`, `nav2_map_server`, and RViz 2
- For V2V, one ESP32-C3 with compatible firmware per vehicle, plus PySerial and NumPy
- A configured VESC and Hokuyo LiDAR connected to the F1Tenth vehicle

## Build

```bash
cd ~/newf1_ws
source /opt/ros/humble/setup.bash
colcon build
source install/setup.bash
```

## Quick start

Use separate terminals for the main processes:

```bash
# Terminal 1: VESC, LiDAR, and sensor transforms
VESC_PORT='/dev/serial/by-id/<verified-vesc-id>'
ros2 launch my_robot_bringup robot.launch.py vesc_port:="$VESC_PORT"

# Terminal 2: LiDAR-IMU Cartographer
ros2 launch my_cartographer_config cartographer.launch.py

# Terminal 3: Cartographer-derived vehicle motion
ros2 launch vehicle_state_estimator cartographer_velocity.launch.py
```

The estimator publishes `/cartographer_velocity/speed`, `/vx`, `/vy`,
`/movement_direction`, `/heading`, and `/forward_speed`. Its validated defaults are a
`1.0 s` pose-history window and a `0.005 m/s` deadband. `forward_speed` is the map-frame
velocity projected onto the vehicle heading, so forward and reverse motion have opposite signs.

If `vesc_port` is omitted or empty, the driver uses the YAML setting `/dev/sensors/vesc`,
which requires the race car's udev rule. On another host, pass its verified
`/dev/serial/by-id/` device path explicitly. If starting the driver separately, pass `start_vesc:=false` to robot bringup;
do not run two VESC drivers against the same device.

For a wheel-speed odometry comparison beside Cartographer, run:

```bash
ros2 run vesc_ackermann vesc_to_odom_node --ros-args \
  --params-file vesc_odom_calibrated.yaml \
  -p speed_deadband:=0.05 \
  -p publish_tf:=false \
  -p use_servo_cmd_to_calc_angular_velocity:=false \
  -r odom:=/vesc/odom
```

The parameter file must contain the measured `speed_to_erpm_gain` and
`speed_to_erpm_offset`. Use `speed_deadband:=0.0` only for the low-speed comparison run. Keeping
`publish_tf:=false` prevents the comparison node from competing with Cartographer for the
`odom -> base_link` transform.

Before each command, run `source ~/newf1_ws/install/setup.bash`. Do not start a second
`urg_node` manually while `robot.launch.py` is running; duplicate drivers caused the LiDAR
rate to fall from approximately 10 Hz to an intermittent 0.06-0.17 Hz during testing.

See [Vehicle operations](docs/OPERATIONS.md) for SSH setup, ROS domain configuration,
RViz checks, map saving, centerline generation, teleoperation, and pure pursuit.

## Validation snapshot

| Signal | Observed rate | Status |
| --- | ---: | --- |
| VESC IMU | 49.993-50.001 Hz | Stable |
| Hokuyo LiDAR | 10.002-10.005 Hz | Stable after duplicate driver removal |
| Occupancy grid `/map` | 1.000 Hz | Stable |
| Cartographer-derived speed | 0.426-0.726 m/s for the reported moving samples in the powered test | Responsive during remote-controlled driving |
| Direction-heading agreement | Within +/-10 degrees for 13 of 15 displayed powered-test samples | Internally consistent; no external ground truth |
| Signed forward speed | Approximately +0.29 and -0.33 m/s during manual forward/reverse checks | Forward and reverse signs verified |
| VESC comparison | VESC about -0.158 to -0.295 m/s while Cartographer forward speed was positive | Sign mismatch identified; comparison not synchronized |

Cartographer was observed subscribing to both `/scan` and `/sensors/imu/raw`, while the
`map -> base_link` transform updated continuously. The documented sensor, TF, frequency,
deadband, USB-port, and pose-derived motion changes were validated on the vehicle under Linux.
The powered test establishes functional, real-time consistency, not absolute accuracy: no
independent ground truth was recorded. Synchronized comparison, forward-sign alignment, and
calibration of the provisional VESC gain `4614.0` remain next-stage work.

In the November 6 investigation, IMU and LiDAR returned at approximately 49.99 Hz and 9.97 Hz.
The November 13 single-vehicle check confirmed normal sensor and localization operation and
corrected centerline alignment. The report records a qualitative overlay check and leaves
quantitative localization accuracy and controller performance for future tests.

On November 20, the vehicle sustained approximately 10 Hz LiDAR and 50 Hz IMU streams,
updated Cartographer submaps and published live `map -> base_link`. The laboratory occupancy
grid measured 95 × 181 cells at 0.05 m per cell, with origin near `(-1.40, -4.30)` m. This
verified the mapping pipeline and informed the later shared master map.

On November 27, the historical map loaded as frozen trajectory 0 with 1,011 nodes and no
active trajectory. The 239 × 240 grid was published at 0.05 m per cell. In a separate field
recording, 232 of 546 persistent LiDAR endpoints fell in areas unknown to the older map and
two candidate poses remained 2.85 m apart. Those observations motivated a fresh map and
further field testing. See the [November 27 technical note](docs/research/2026-11-27-research-journal.md).

On December 10, the chanky archive recorded successful global relocalization and a LiDAR
matching score of 0.99. The team subsequently reported autonomous driving on both cars and
a successful real-track overtake. The archive predates those runs. Pose and speed accuracy,
repeatability, and communication reliability remain to be measured. A recorded relocalization
crash and stale console indicator still need follow-up.

## Research record

Research Journal files follow one naming rule: `YYYY-MM-DD-research-journal.{md,pdf}`.
PDF names use the journal's report date. Repository Markdown notes and code-diff snapshots retain
their original record dates when they were prepared later in the same weekly cycle.

| Report date | Research Journal | Code diff | Main focus |
| :--- | :--- | :--- | :--- |
| **2026-10-01** | [PDF](docs/research/2026-10-01-research-journal.pdf) | [Integration patch](docs/research/2026-10-04-integration-code-diff.patch) | Initial VESC IMU and LiDAR-Cartographer integration |
| **2026-10-08** | [PDF](docs/research/2026-10-08-research-journal.pdf) · [Technical note (Oct 10)](docs/research/2026-10-10-research-journal.md) | [Patch (Oct 10)](docs/research/2026-10-10-code-diff.patch) | VESC telemetry, low-speed odometry visibility, and the calibration plan |
| **2026-10-15** | [PDF](docs/research/2026-10-15-research-journal.pdf) · [Technical note](docs/research/2026-10-15-research-journal.md) | [Patch](docs/research/2026-10-15-code-diff.patch) | Cartographer motion estimator and low-speed filter tuning |
| **2026-10-23** | [PDF](docs/research/2026-10-23-research-journal.pdf) · [Technical note](docs/research/2026-10-23-research-journal.md) | [Patch](docs/research/2026-10-23-code-diff.patch) | Powered validation, signed forward speed, and the VESC calibration plan |
| **2026-11-06** | [PDF](docs/research/2026-11-06-research-journal.pdf) · [Technical note](docs/research/2026-11-06-research-journal.md) | [Patch](docs/research/2026-11-06-code-diff.patch) | Centerline recovery, localization, and map-coordinate alignment |
| **2026-11-13** | [PDF](docs/research/2026-11-13-research-journal.pdf) · [Technical note](docs/research/2026-11-13-research-journal.md) | — | Centerline and localization synchronization; two-vehicle state-sharing plan |
| **2026-11-20** | [PDF](docs/research/2026-11-20-research-journal.pdf) · [Technical note](docs/research/2026-11-20-research-journal.md) | — | Vehicle mapping checks and preparation for a shared master map |
| **2026-11-27** | [PDF](docs/research/2026-11-27-research-journal.pdf) · [Technical note](docs/research/2026-11-27-research-journal.md) | [Patch](docs/research/2026-11-27-code-diff.patch) | Frozen-map relocalization, offline pose initialization, and versioned field maps |
| **2026-12-03** | [PDF](docs/research/2026-12-03-research-journal.pdf) | [Integration commit](https://github.com/YatmingLuk/F1-Tenth/commit/97b1c2c) | ESP32-C3 integration and bidirectional ESP-NOW field validation |
| **2026-12-10** | [PDF](docs/research/2026-12-10-research-journal.pdf) · [Technical note](docs/research/2026-12-10-research-journal.md) | [Estimator fix](docs/research/2026-12-10-research-journal.md#estimator-fix) | Shared-map relocalization, two-car autonomous driving, and on-track overtaking |
| **2026-12-15** | [Research record](docs/research/2026-12-15-research-journal.md) | — | Fall closeout, vehicle-specific changes, and offline and field results |

See the [research archive index](docs/research/README.md) for the naming convention and the
complete record list.

## Contributors

The F1Tenth project team developed the two-car system. Yiming Lu prepared LiDAR-IMU
integration, Cartographer configuration, validation, and repository documentation. The
Chanky workstream developed lead-vehicle integration and its console. The Yahboom
workstream developed rear-vehicle overtaking, calibration and experiment recording.
The two workstreams contributed to the shared-map and V2V integration.
[Semester contributions](docs/research/2026-fall-technical-summary.md#contributions-by-workstream)
