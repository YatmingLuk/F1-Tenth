# F1TENTH Fall 2026 technical summary

## What the semester established

The project integrated Hokuyo LiDAR and VESC IMU data with Cartographer, established a frozen-map localization and centerline workflow, and built a two-car ESP-NOW link. The December 10 record reports autonomous driving on both cars and an on-track overtake. The December 15 reports add identified failure cases and leave repeatable moving-lead overtaking open. [Research archive](README.md) · [December 15 research record](2026-12-15-research-journal.md)

## Architecture across the semester

| Layer | Published by December 10 | December 15 reference |
| --- | --- | --- |
| Localization | LiDAR/IMU fusion, frozen-map initialization, pose-derived motion, and automatic Chanky relocalization | The same localization and shared map foundation supports both roles. Updated Yahboom control-side handling is specific to that workspace. |
| Shared V2V | ESP32-C3/ESP-NOW, shared map and centerline identity, pose validity and link diagnostics | The archived Chanky V2V source and the five checked shared-map files match their December 10 archive versions. Chanky's optional route inset retains the original V2V reference. |
| Chanky lead | `car_lead` with a PyQt control console and stable VESC device configuration | Constant-cruise experiment during a pass, inset route with geometry checks, console changes and a desktop launcher. Offline checks have open failures. |
| Yahboom rear | Separate rear-car workspace with the overtaking role | Weighted selection, recovery, calibration and logging changes, additional map assets, and a moving-lead field experiment with zero passes in the representative record. |
| Evaluation | Field link, mapping/localization checks and a December 10 field demonstration | Reported aggregate simulation comparison and two illustrative December 15 field segments. The raw episode records and field bags were unavailable during review. |

## Contributions by workstream

- **Localization and research documentation.** Yiming Lu's published contributions include LiDAR–IMU integration, Cartographer configuration, validation, and repository documentation.
- **Chanky lead-car integration.** The front-car workstream covers lead behavior, VESC integration, the lead console and the route-geometry experiment.
- **Yahboom rear-car integration.** The rear-car workstream covers candidate selection, the overtaking state and recovery behavior, vehicle calibration, the rear console and experiment recording.
- **Joint research.** The two workstreams share the map/centerline reference and V2V interfaces. They contributed the two-car integration and field evidence. The available records support attribution by workstream. Individual ownership of additional modules remains to be confirmed by the team.

## Outcome and remaining research questions

The system demonstrated a common coordinate frame, communication, and two vehicle roles. The latest offline comparison reported faster path selection with poorer overtaking and collision outcomes. The most recent representative field comparison recorded passes around an almost stationary lead car and zero passes around a moving lead car. The remaining questions concern repeatable moving-lead overtaking, failure recovery, vehicle shape and steering calibration, and matched release and experiment records. [Version record](../../VERSION_RECORD.md) · [Technical changelog](../../CHANGELOG.md)
