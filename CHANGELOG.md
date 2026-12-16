# F1TENTH technical changelog

Entries distinguish the code on F1-Tenth's main branch from changes in the two vehicle snapshots. The December 15 entry is a documentation draft under review.

## 2026-12-15 | Fall closeout

- **Chanky snapshot.** The lead-vehicle experiment holds cruise speed during a pass and adds an optional inset route with clearance and turning-radius checks. The shared centerline still provides the V2V reference. The snapshot also changes the desktop launcher and console. Source and deployment changes await supervisor review.
- **Yahboom snapshots.** The early integration adds weighted candidate selection, lookup and warm-up changes, map asset selection, and ROS bag recording. The later rear-car snapshot documents recovery and return-to-line behavior, changes to relative distance and calibration, and the representative field outcomes. These changes belong to the Yahboom workspace.
- **Evidence.** The December 13 simulation record reports lower selection time alongside fewer successful overtakes and more collision episodes. The December 15 rear-car report records passes around an almost stationary lead car and zero passes in the representative moving-lead run. The lead-car snapshot reports two incomplete simulation-check runs and leaves its final changes without a documented physical test result.

[December 15 research record](docs/research/2026-12-15-research-journal.md) · [Fall technical summary](docs/research/2026-fall-technical-summary.md)

## 2026-12-10 | Published

- PR #11 added the weekly research record, estimator startup fix, the forward-centerline byte comparison, and a redrawn README architecture figure.
- PR #12 integrated the validated Chanky V2V bridge, console, scan-based global relocalization, lead-vehicle package, and stable VESC port configuration. The V2V package moved from the December 3 submodule pin to source tracked within F1-Tenth.
- The weekly report records autonomous driving on both cars and a field overtake. The exact deployed revisions corresponding to that report were unavailable in the reviewed material.

[PR #11](https://github.com/YatmingLuk/F1-Tenth/pull/11) · [PR #12](https://github.com/YatmingLuk/F1-Tenth/pull/12) · [December 10 research record](docs/research/2026-12-10-research-journal.md)

## 2026-12-03 | Published

- Integrated the ESP32-C3/ESP-NOW bridge and recorded bidirectional packet reception. The research record keeps link validation, shared-frame pose, and subsequent driving performance as separate evidence.

[December 3 journal](docs/research/2026-12-03-research-journal.pdf) · [V2V integration commit](https://github.com/YatmingLuk/F1-Tenth/commit/97b1c2c)

## 2026-11-06 to 2026-11-27 | Published

- Restored centerline alignment and documented map capture, the same-session map workflow, and frozen-map localization checks. The November 27 record includes the older-map field mismatch and unresolved pose ambiguity.

[November research records](docs/research/README.md#journal-index)

## 2026-10-01 to 2026-10-23 | Published

- Integrated the LiDAR and VESC IMU pipeline with Cartographer. Added low-speed odometry handling, stable USB identification, and pose-derived motion and signed forward speed. The records retain the unresolved VESC speed calibration and synchronization questions.

[October research records](docs/research/README.md#journal-index)
