# F1TENTH Research Archive

This directory stores the weekly research record in a predictable, date-first format.

## Semester closeout

[Portfolio](../../README.md) · [Team summaries](2026-fall-technical-summary.md) · [Version record](../../VERSION_RECORD.md) · [Evidence and charts](../SHOWCASE_EVIDENCE.md)

- **December 18** · [Final project report](2026-12-18-joint-final-journal.pdf), joint paper of the perception, control and planning workstreams and the track experiment.
- **December 17** · [Sensing team final journal](2026-12-17-final-semester-journal.pdf), reading edition with map-only console views.
- **December 15** · [Vehicle snapshots and offline comparison](2026-12-15-research-journal.md), including the moving-lead case and failed checks.
- **December 13** · [Offline planning comparison](evidence/2026-12-13-reported-simulation-summary.csv), reported totals across 132 episodes.
- **Track demos** · [Three recordings and source notes](../SHOWCASE_EVIDENCE.md#track-footage), with no confirmed run dates.
- **Evidence files** · [SHA-256 index](evidence/manifest.csv) and [offline consistency checks](evidence/check_tables.py).

## Technical reports and source material

[Perception](../perception/README.md) · [Control](../control/README.md) · [Planning](../planning/README.md) · [Dual-vehicle GUI](../gui/README.md) · [Release notes](../releases/v1.0.0-fall2026.md)

The individual pages are research summaries prepared from the records. See the [presentation index](../SHOWCASE_EVIDENCE.md#presentation-index), [offline checks](evidence/offline-checks.csv) and [data availability](../SHOWCASE_EVIDENCE.md#data-availability) for the original material, derived tables and remaining gaps.

## Naming convention

| Artifact | File name |
| :--- | :--- |
| Readable technical journal | `YYYY-MM-DD-research-journal.md` |
| Original submitted journal | `YYYY-MM-DD-research-journal.pdf` |
| Code diff, when source changes are recorded | `YYYY-MM-DD-code-diff.patch` |

PDF names use the date printed in the submitted journal. Markdown technical notes and patch
files keep the date on which their repository record was prepared. A technical note may therefore
carry a slightly later date than the PDF for the same weekly cycle.

## Journal index

| Report date | Research Journal | Code diff | Main focus |
| :--- | :--- | :--- | :--- |
| **2026-10-01** | [PDF](2026-10-01-research-journal.pdf) | [Integration patch](2026-10-04-integration-code-diff.patch) | Initial VESC IMU and LiDAR-Cartographer integration |
| **2026-10-08** | [PDF](2026-10-08-research-journal.pdf) · [Technical note (Oct 10)](2026-10-10-research-journal.md) | [Patch (Oct 10)](2026-10-10-code-diff.patch) | VESC telemetry, low-speed odometry visibility, and the calibration plan |
| **2026-10-15** | [PDF](2026-10-15-research-journal.pdf) · [Technical note](2026-10-15-research-journal.md) | [Patch](2026-10-15-code-diff.patch) | Cartographer motion estimator and low-speed filter tuning |
| **2026-10-23** | [PDF](2026-10-23-research-journal.pdf) · [Technical note](2026-10-23-research-journal.md) | [Patch](2026-10-23-code-diff.patch) | Powered validation, signed forward speed, and the VESC calibration plan |
| **2026-11-06** | [PDF](2026-11-06-research-journal.pdf) · [Technical note](2026-11-06-research-journal.md) | [Patch](2026-11-06-code-diff.patch) | Centerline recovery, localization, and map-coordinate alignment |
| **2026-11-13** | [PDF](2026-11-13-research-journal.pdf) · [Technical note](2026-11-13-research-journal.md) | — | Centerline and localization synchronization; two-vehicle state-sharing plan |
| **2026-11-20** | [PDF](2026-11-20-research-journal.pdf) · [Technical note](2026-11-20-research-journal.md) | — | Vehicle mapping checks and preparation for a shared master map |
| **2026-11-27** | [PDF](2026-11-27-research-journal.pdf) · [Technical note](2026-11-27-research-journal.md) | [Patch](2026-11-27-code-diff.patch) | Frozen-map relocalization, offline pose initialization, and versioned field maps |
| **2026-12-03** | [PDF](2026-12-03-research-journal.pdf) | [Integration commit](https://github.com/YatmingLuk/F1-Tenth/commit/97b1c2c) | ESP32-C3 integration and bidirectional ESP-NOW field validation |
| **2026-12-10** | [PDF](2026-12-10-research-journal.pdf) · [Technical note](2026-12-10-research-journal.md) | [Estimator fix](2026-12-10-research-journal.md#estimator-fix) | Shared-map relocalization, two-car autonomous driving, and on-track overtaking |

The October 4 patch predates the weekly naming convention and is retained as the integration
baseline associated with the October 1 journal.
