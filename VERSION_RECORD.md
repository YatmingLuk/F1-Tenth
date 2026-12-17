# F1TENTH Fall 2026 version record

The [v1.0.0-fall2026 research archive](docs/releases/v1.0.0-fall2026.md) identifies the semester portfolio. The table records source revisions inspected on December 17. A source revision alone cannot identify a field deployment.

| Role | Revision | Evidence and scope |
| --- | --- | --- |
| Archive preparation base | `e934d8a7896a638fc64515cc3c4ea0db1c4de88c` | [PR #19](https://github.com/YatmingLuk/F1-Tenth/pull/19) added the SOLab credit after the portfolio, figures, videos and replay in PRs #15–18. |
| Portfolio base | `a88f51e0521eefe687f385516ef5567198722ed1` | [PR #14](https://github.com/YatmingLuk/F1-Tenth/pull/14) integrated Chanky. The tree matches the 17-file change at 83e9997. The baseline contains 35 commits and ten weekly PDFs. |
| December 10 integration | `6b2a8c2d9106449f7f4bd5ff537381f328af8f0d` | `main` contains the three PR #11 commits and the PR #12 Chanky software import. At this historical revision, the [PR #13](https://github.com/YatmingLuk/F1-Tenth/pull/13) baseline contained 33 commits and 25 files under `docs/research/`. |
| Chanky final reference | `85917125b55791bd44576a2c5ee164d5f5a28e94` | The one-commit snapshot identifies the Chanky lead-route and console changes. The wrapper README describes both cars, although this tree contains only Chanky and shared-map files. |
| Yahboom final reference | `3330b670845c1ffbf5ada0e94e7f6cc66ab56bad` | The one-commit rear-car snapshot supplies the later December 15 field report and Yahboom-specific code. |
| Joint earlier reference | `86e735f0802338ddfee0b779c43f476815b3bd3a` | The three-commit shared snapshot contains both workspaces and the original December 10 archives. Its December 13 simulation table also appears in the Chanky final wrapper README. |
| Chanky embedded history | `35dc532999125a815d055bd798a72da47178e597` | The December 10 tar contains this December 3 base and separately contains the December 10 working-tree changes. |
| December 10 Yahboom archive | SHA-256 below | The archive has an embedded Git history whose HEAD could not be resolved. Its files can be compared directly with later snapshots. |

[Published portfolio base](https://github.com/YatmingLuk/F1-Tenth/commit/a88f51e0521eefe687f385516ef5567198722ed1) · [December 10 integration](https://github.com/YatmingLuk/F1-Tenth/commit/6b2a8c2d9106449f7f4bd5ff537381f328af8f0d) · [Chanky final](https://github.com/satellist/20261215_oldcar_final/commit/85917125b55791bd44576a2c5ee164d5f5a28e94) · [Yahboom final](https://github.com/satellist/20261215__car_final/commit/3330b670845c1ffbf5ada0e94e7f6cc66ab56bad) · [Joint earlier snapshot](https://github.com/satellist/20261215_two-vehicle-communication-main/commit/86e735f0802338ddfee0b779c43f476815b3bd3a)

## How to interpret the sources

The team pushed the December 3 integration from the race car’s Jetson. December 10 work took place on a shared computer. The Chanky archive preserves a working tree based on a separate project history. The successful drive happened after this archive. The shared session map carried the timestamp 20261210_1737. The December 15 console views and inset experiment refer to a later session, 20261215_1958.

The December 10 archive also records a Cartographer abort after repeated requests and a green console indicator after localization stopped. The [original note](docs/research/2026-12-10-research-journal.md#open-validation) leaves their resolution in the successful session unknown.

The root README of the Chanky snapshot also covers the other car. The nested workspace notes identify what belongs to each vehicle. Compared with the Chanky workspace, the published base matches 240 paths exactly. Fourteen files differ, including package metadata, the estimator and VESC settings. Two operational notes occur only in the snapshot. Three December research files occur only in the published tree. This comparison excludes the wrapper and separate maps directory.

The portfolio preserves the aggregate CSV and adapts the technical notes from the closed [PR #13](https://github.com/YatmingLuk/F1-Tenth/pull/13) at `19e0af2`. That proposal predates the Chanky merge.

## Archive scope

The Chanky source and launcher at `e934d8a` match `a88f51e`. The archive preparation changes package descriptions and license fields in four packages, replaces a VESC README badge and adds [license notices](LICENSE.md). Runtime logic, settings, launch files, board image and package versions remain unchanged. The archive includes the Chanky workspace. Yahboom remains a separate source reference.

The [manifest](docs/research/evidence/manifest.csv) records SHA-256 over Git file bytes for indexed records, alongside separate hashes for external and offline sources. Editorial labels such as `portfolio-v8` identify document revisions. The manifest excludes itself and does not cover the entire software tree. Use the Git revision for full source identity.

## Demonstration footage

The [three public track videos](docs/SHOWCASE_EVIDENCE.md#track-footage) derive from slides 38, 39 and 42. The presentation supplies no run IDs linking these clips to a specific deployment. The simulation on slide 36 is separate.

## Console evidence

The [paired GUI records](docs/gui/README.md) come from two December 15 captures supplied by the team. The Chanky code comparison uses the portfolio base and Yahboom uses 3330b67. The snapshots corroborate interface behavior, but the captures do not identify the exact binaries. The public archive contains redacted derivatives. The original journal and original images remain in local custody.

## Archive identity and dependencies

The December 10 tar files in the joint repository are byte-identical to the previously preserved local copies.

| File | SHA-256 |
| --- | --- |
| `chanky_20261210.tar.gz` | `6b744e79f94e75c59bfa174a49c5af2bef962c739477085fe7ba5ca879a24055` |
| `yahboom_20261210.tar.gz` | `d97a31d0547d7bc9ee59237878c765e2f252352662edac0a28c0f4bb4bec1058` |

December 3 used the upstream `car_v2v` revision `cb58bc4f33a7bccdf65801378a2a9db5660c7418`. PR #12 placed the later Chanky implementation under `src/car_v2v` as ordinary tracked files. Multiple ROS packages declare version `0.1.0` across snapshots, so the Git revision and file identity are required to distinguish implementations. The source manifests specify ROS 2 Humble-era packages, Cartographer, NumPy, PyQt5 and pyserial. Yahboom also declares Numba, SciPy, Pillow and PyYAML, and the later ROS message definition has a different schema. Installed dependency versions and the simulator environment lock are unavailable in the reviewed records. The rear-car integration notes cite `f1tenth_benchmarks` revision `9b24294`. Its repository and full hash have yet to be confirmed. [December 3 upstream revision](https://github.com/satellist/f1_communication/commit/cb58bc4f33a7bccdf65801378a2a9db5660c7418)

## Evidence status

| Date | Available evidence | Missing for reproducibility |
| --- | --- | --- |
| 12/03 field link | Weekly journal records bidirectional ESP-NOW packet receipt | Synchronized end-to-end reliability and loss measurements |
| 12/10 field demonstration | Weekly journal and team report record two-car autonomous driving and an on-track overtake | Exact deployed revisions and primary logs for the successful run |
| 12/13 offline simulation | Source-reported aggregate results, preserved as CSV | Per-episode records, seeds and map IDs, concrete simulator versions, and latency samples and aggregation rule |
| 12/15 Chanky | Lead-workspace report with two simulation checks, geometry results, and stated test limitations | Primary test output and a physical test record for the final lead-car changes |
| 12/15 Yahboom | Rear-workspace report with two illustrative bag segments and test outcomes | The 17 bags reported by the team, exact per-run inputs and parameters, and paired deployment logs |

[December 13 aggregate evidence](docs/research/evidence/2026-12-13-reported-simulation-summary.csv) · [December 15 research record](docs/research/2026-12-15-research-journal.md)
