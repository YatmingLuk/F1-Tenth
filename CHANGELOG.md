# F1TENTH technical changelog

Entries distinguish the code on F1-Tenth's main branch from changes in the two vehicle snapshots. The dates refer to research milestones. The linked merges identify the published code.

## v1.0.0-fall2026 | Research archive

- [PR #15](https://github.com/YatmingLuk/F1-Tenth/pull/15) assembled the three teams’ research and both console views. [PR #16](https://github.com/YatmingLuk/F1-Tenth/pull/16) revised the architecture and planning figures.
- [PR #17](https://github.com/YatmingLuk/F1-Tenth/pull/17) added three silent track videos. [PR #18](https://github.com/YatmingLuk/F1-Tenth/pull/18) added a borderless 2× replay of the outside pass. [PR #19](https://github.com/YatmingLuk/F1-Tenth/pull/19) consolidated the homepage credit under SOLab.
- The [licensing guide](LICENSE.md) records package terms, firmware notices and media rights. Four packages now explicitly record the lack of a confirmed license. The VESC documentation uses a local license badge in place of an unavailable upstream CI badge.
- The [offline checks](docs/SHOWCASE_EVIDENCE.md#offline-checks) cover seven test files and four evidence tables. Vehicle behavior, firmware, launch files, calibration and ROS package versions are unchanged from the Chanky integration.

## 2026-12-18 | Joint final report

The [joint final report](docs/research/2026-12-18-joint-final-journal.pdf), *PASS: Planning and State Sharing for Two-Car Autonomous Overtaking*, presents the perception, control and planning workstreams and the track experiment as one paper. It replaces the sensing-team journal as the final document linked from the portfolio. The [sensing journal](docs/research/2026-12-17-final-semester-journal.pdf) stays in the archive. No code, launch file or calibration value changed.

## 2026-12-17 | Semester archive

The [team synthesis](docs/research/2026-fall-technical-summary.md) and [evidence register](docs/SHOWCASE_EVIDENCE.md) connect the final sensing journal with the control and planning presentations. The archive separates field reports, simulation and repository history.

The portfolio now includes independent [perception](docs/perception/README.md), [control](docs/control/README.md) and [planning](docs/planning/README.md) reports, the [console comparison](docs/gui/README.md), a test index and [release notes](docs/releases/v1.0.0-fall2026.md).

## 2026-12-15 | Fall closeout

- **Dual-vehicle GUI.** December 15 captures document two graphical workflows in place of separate ROS terminals. Chanky combines localization feedback, peer checks and lead-route supervision. Yahboom combines localization, chassis monitoring and overtaking diagnostics. A map match, a running process and a validated planning asset are separate indicators.

- **Chanky snapshot.** The lead-vehicle experiment holds cruise speed during a pass and adds an optional inset route with clearance and turning-radius checks. The shared centerline still provides the V2V reference. The snapshot also changes the desktop launcher and console. [PR #14](https://github.com/YatmingLuk/F1-Tenth/pull/14) integrated the Chanky changes. No final physical test of that exact build was documented.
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
