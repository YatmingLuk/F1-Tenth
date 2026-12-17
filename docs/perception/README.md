# Perception · When do two poses describe the same place?

[Portfolio](../../README.md) · [Final sensing journal](../research/2026-12-17-final-semester-journal.pdf) · [Console evidence](../gui/README.md)

## Objective

The planner needs to know where both vehicles are along the same track. That requires a stable pose, an interpretable speed and a common spatial reference. The team tested these assumptions separately before combining them in the two consoles.

## Recovering the sensor streams

The Hokuyo stream initially appeared at roughly 0.06–0.17 Hz. The team traced duplicate access to the LiDAR, removed the second publisher and observed about 10 Hz. The VESC IMU supplied roughly 50 Hz. Acceleration and angular rate were converted to m/s² and rad/s. Static transforms connected the laser and IMU mounts to the vehicle. Cartographer owned the dynamic pose chain, avoiding a competing odometry transform.

A live topic alone was insufficient. The team checked Cartographer’s subscriptions to both streams, the composed map-to-base transform and the occupancy grid. [October 1 journal](../research/2026-10-01-research-journal.pdf) · [Integration record](../IMU_LIDAR_CARTOGRAPHER.md)

## Measuring motion near zero

Two different mechanisms produced misleading low speeds. Wheel odometry suppressed small VESC readings through its own deadband. Differentiating Cartographer positions instead amplified small pose changes at rest. The team compared measurement windows with a slow manual push.

| Pose estimator comparison | Observation |
| --- | --- |
| 0.5 s window and 0.010 m/s threshold | Stationary spikes reached roughly 0.010–0.020 m/s. |
| 0.025 m/s threshold | Suppressed the spikes but also hid a push averaging 0.0184 m/s. |
| 1.0 s window and 0.005 m/s threshold | Preserved the slow translation at the cost of slower response. |

For signed speed, the team projected map-frame velocity onto the heading, `v_forward = vx cos(θ) + vy sin(θ)`. Manual checks reached approximately +0.29 and −0.33 m/s. In a powered sequence the displayed moving samples spanned 0.426–0.726 m/s. Movement direction and heading agreed within 10° for 13 of 15 displayed samples. The VESC comparison showed an opposite sign convention and lacked synchronization. This establishes internal consistency only.

[Low-speed telemetry](../research/2026-10-10-research-journal.md) · [Filter comparison](../research/2026-10-15-research-journal.md) · [Signed speed and field samples](../research/2026-10-23-research-journal.md)

## Separating coordinate error from estimation error

Restoring a compatible NumPy and OpenCV pair recovered the 500-point centerline generator. The first point still lay near y = 9.01 m while the live map ended near y = 4.75 m. The team traced the discrepancy to different map origins and tied the PBStream, occupancy grid, metadata and centerline to one mapping session.

The frozen-map test loaded 1,011 historical nodes without starting a new active trajectory. The historical node had a nonzero translation and rotation. The seed conversion used its full orientation and the IMU mounting transform.

`T_reference_imu = inverse(T_map_reference) × T_map_base × T_base_imu`

An apparent error near 0.11 m included a 0.10 m offset between the synthetic world and map origins. Expressing ground truth in the correct frame yielded 8.2, 7.5 and 15.0 mm final error in the three earlier comparisons. Only the evaluation reference changed.

[November 6 diagnosis](../research/2026-11-06-research-journal.md) · [November 13 alignment](../research/2026-11-13-research-journal.md) · [Master Map preparation](../research/2026-11-20-research-journal.md)

## Twelve synthetic trials

Each condition ran twice. The journal reports 25,354 TF records. The table preserves the rounded condition summaries. P95 covers the final five seconds.

| Condition | Final XY, mm | Absolute yaw, ° | XY P95, mm |
| --- | ---: | ---: | ---: |
| Correct seed | 11.50 | 0.895 | 12.0 |
| Old-world seed | 11.50 | 0.895 | 12.0 |
| 500 mm and 10° offset | 11.44 | 0.889 | 12.1 |
| IMU gravity perturbation | 16.20 | 0.901 | 17.5 |
| Nonzero reference | 6.87 | 0.368 | 6.87 |
| Optimization and cross-trajectory constraints disabled | 8.84 | 0.063 | 8.29 |

These results cover planar synthetic localization. The individual traces and repeated reports were unavailable for reanalysis. [November 27, table 4](../research/2026-11-27-research-journal.pdf) · [CSV](../research/evidence/2026-11-27-synthetic-localization.csv)

## A real scan exposed a different problem

![Persistent LiDAR endpoints over an earlier occupancy grid](../media/lidar_map_comparison.jpg)

On November 26, 143 stationary scans over 14.26 s gave a median range standard deviation of 3.53 mm for persistent returns. Yet 232 of 546 endpoints fell in unknown regions of the older map. Two fits separated by 2.85 m differed in cost by just 7.36 mm. Stable range readings could not resolve a changed layout.

The team adopted a session-specific Master Map. On December 10, matching XY values still gave different centerline IDs because the files used different line endings. The [console](../gui/README.md) therefore distinguishes map agreement, centerline consistency and pose quality. Independent track truth and synchronized velocity calibration remain open.

[Field study](../research/2026-11-27-research-journal.md) · [December 10 comparison](../research/2026-12-10-research-journal.md) · [Five archived pairs](../research/evidence/2026-12-10-map-comparison.csv)
