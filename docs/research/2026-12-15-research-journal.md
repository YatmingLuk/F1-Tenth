# F1TENTH research record | 2026-12-15

This semester-end draft combines the Chanky lead-car report, the Yahboom rear-car report, and the joint integration record. The two workspaces describe different roles and validation stages.

## Chanky lead-car experiment

The final Chanky snapshot records two changes to the lead-car experiment. The lead car holds cruise speed during overtaking, and the console can preview an inset route and check wall clearance and turning radius. The base centerline remains the shared V2V reference. A desktop launcher and changes to shell startup are also present in the reference snapshot.

The report records 17 unit tests passing, followed by two simulation-check runs with 18/20 and 19/20 checks passing. Shutdown raised an exception in both new runs. The report also notes shutdown failures in 3 of 5 prior-version runs. The acceleration-slope check first took 2.23 s against a 2.2 s limit and passed on rerun at 1.33 s. The no-window GUI check and pure-pursuit model check are offline evidence. The Chanky report leaves the December 15 changes without a documented physical test result. [Chanky report](https://github.com/satellist/20261215_oldcar_final/blob/85917125b55791bd44576a2c5ee164d5f5a28e94/20261210_f1_oldcar/README.md)

### Reported route geometry

| Inset | Minimum wall clearance | Minimum turning radius | Route length | Console outcome in source |
| ---: | ---: | ---: | ---: | --- |
| 0.00 m | 0.47 m | 0.60 m | 10.48 m | Allowed |
| 0.20 m | 0.29 m | 0.46 m | 9.17 m | Allowed |
| 0.30 m | 0.19 m | 0.39 m | 8.53 m | Allowed with warning |
| 0.50 m | 0.01 m | 0.26 m | 7.26 m | Blocked |

These are source-reported geometry and console outcomes. The report ties them to map `map_20261215_1958`. That map is present in the Yahboom snapshot. The runtime route and shared V2V reference can differ, so the reported shorter route also changes the relationship between cruise speed and progress along the reference frame.

## Yahboom rear-car experiment

The earlier joint snapshot describes weighted-cost selection, reusable lookup and sampling, updated map and asset selection, and ROS bag recording. The later Yahboom snapshot describes startup recovery, return-to-centerline behavior, relative-distance handling, calibration changes, and collision visualization. These remain rear-car changes. [Joint integration](https://github.com/satellist/20261215_two-vehicle-communication-main/blob/86e735f0802338ddfee0b779c43f476815b3bd3a/README.md) · [Yahboom field report](https://github.com/satellist/20261215__car_final/blob/3330b670845c1ffbf5ada0e94e7f6cc66ab56bad/20261210_car/f1tenth-main/README.md)

The Yahboom report lists 17 captured bags and summarizes two representative segments.

| Reported segment | Lead-car behavior | Reported outcome |
| --- | --- | --- |
| 93 s | Almost stationary | Five behind-to-ahead transitions. One occurred during startup recovery. Ambiguous lead projection was followed by about 10 s stopped near the end. |
| 121 s | Moving at about 0.65 m/s | Zero passes. Yahboom remained roughly 0.7–1.7 m behind despite spending much of the segment in overtaking mode. |

The source reports intermittent slowing and near stops in the moving-lead segment. A longer outside path and slowing were proposed as possible explanations. Causality remains open. The 38/39 rear-car unit-test result includes a performance-test failure. Candidate values agreed, but the reported speedup was about 1.3× against a 5× test threshold. Left steering symmetry was assumed by the calibration report. The collision overlay had yet to be observed on a physical run. The bags and synchronized traces were unavailable during this review.

## December 13 offline comparison

The source reports 132 total episodes, 11 maps, three lead speeds, two seeds, and 90 s per episode. The map/speed/seed product yields 66 scenario combinations. The total is consistent with two methods covering all combinations, but the inputs available for this review lack the per-method ledger, actual seed values, exclusions and pairing. Keep event counts as reported and avoid rate or uncertainty claims.

| Metric | Earlier policy | Weighted-cost policy |
| --- | ---: | ---: |
| Successful overtakes | 10 | 4 |
| Episodes with collisions | 10 | 14 |
| Reported path selection time | 6.3 ms | 0.7 ms |

The two reported timing values give a 9× ratio. The timing statistic, hardware conditions and raw samples were unspecified. The reported overtaking count fell by six and the collision-episode count rose by four. The source describes stops followed by a rear impact after the lead car completed a lap, loss of trackable candidates near the wall, and some centerlines exceeding the smoothness bound. These are reported failure patterns. Per-episode evidence is needed to measure frequency or establish causes. [Reported aggregate CSV](evidence/2026-12-13-reported-simulation-summary.csv) · [Source simulation account](https://github.com/satellist/20261215_two-vehicle-communication-main/blob/86e735f0802338ddfee0b779c43f476815b3bd3a/README.md#%E5%B7%B2%E7%9F%A5%E5%95%8F%E9%A1%8C%E5%B0%9A%E6%9C%AA%E4%BF%AE%E6%94%B9)

## Release boundary

The published December 10 Chanky packages remain the baseline for F1-Tenth. The December 15 snapshots document further experiments and source changes. The final Chanky lead policy and route processing, Yahboom control and planner changes, launchers, GUI start/stop behavior, calibration, and firmware changes if proposed for deployment require supervisor review. The reported results support the specific tests above. They leave moving-lead overtaking performance and final deployment reproducibility open. [Version and evidence record](../../VERSION_RECORD.md)
