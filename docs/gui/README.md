# Two consoles for one track

[Portfolio](../../README.md) · [Source versions](../../VERSION_RECORD.md) · [Media register](../SHOWCASE_EVIDENCE.md#media)

## What changed

In the terminal workflow, an operator had to correlate transforms, sensor topics, radio messages and process logs across windows. The two graphical interfaces put the current track beside the signals needed to interpret it. Each Jetson has its own application and its own ROS 2 graph. No central ground station is required to draw the two markers.

The December 15 captures are about a minute apart by their desktop clocks. Both select `map_20261215_1958`. They document two views of a session, with no synchronized timestamp for comparing positions. Dark rectangles remove host details, peer identifiers, commands and settings. The original captures stay outside the repository. The screenshot credits and distribution permissions remain subject to team confirmation.

## Chanky · car_console

[![Lead console showing the map at left, localization feedback at right and a process log below](../media/chanky-gui.png)](../media/chanky-gui.png)

**What the image shows.** The status strip reports 10 Hz LiDAR, 50 Hz IMU and a link reading of −63 dBm. The relocalization result shows 0.98 scan agreement and a 0.01 m difference from the current Cartographer position. This compares two internal estimates. The December 10 note gives a separate score of 0.99 for an earlier session.

**Why the two map messages differ.** The green badge compares the vehicles’ map identifiers. The orange warning compares the selected file with the map recorded for each running local process. Here the lead process still references another map. Neither indicator by itself checks the centerline file or establishes pose accuracy.

**How it works.** [RosSide](../../src/car_console/car_console/ros_side.py) runs a ROS executor in a background thread. It collects scans, IMU timing, chassis telemetry, transforms, V2V state and lead status. The [Qt window](../../src/car_console/car_console/main.py) refreshes badges, process output and the [map](../../src/car_console/car_console/map_view.py). The peer marker requires a live link, valid peer pose and no explicit map mismatch. An unknown map match is distinct from a confirmed match.

The V2V panel distinguishes pose hold after a jump, missing localization and missing track progress. A separate centerline check explains when the longitudinal gap is unavailable. The [lead tab](../../src/car_console/car_console/lead_tab.py) adds status and an inset preview with wall clearance and turning-radius checks. The preview may differ from the shared V2V centerline. [Geometry observations](../research/2026-12-15-research-journal.md#reported-route-geometry)

## Yahboom · car_gui

[![Rear console with localization results on the left, map and candidate on the right, and asset diagnostics below](../media/yahboom-gui.png)](../media/yahboom-gui.png)

**What the image shows.** The console reports a 40 Hz scan stream, −62 dBm and standby mode. The localization panel reports an applied trajectory and the map labels candidate 1 with a 0.98 score. The asset log records a completed build alongside `stage_C_D_pending` and `validated: False`. Asset availability alone cannot establish validation or a successful drive.

**How it works.** In the [pinned rear GUI source](https://github.com/satellist/20261215__car_final/tree/3330b670845c1ffbf5ada0e94e7f6cc66ab56bad/20261210_car/f1tenth-main/src/car_gui/car_gui), `ros_bridge.py` collects map, scan, IMU and VESC data. The Qt window receives localization progress, candidate and application results. Its log view can show the combined stream or filter by process.

- `monitor_tab.py` keeps sensor, chassis and Jetson trends. The ROS callbacks collect data while a Qt timer updates the view.
- `v2v_tab.py` displays signal strength, reception, loss, round-trip readings, map and centerline comparisons, and peer validity. It hides stale peer data and briefly extrapolates the marker between messages when speed is valid.
- `overtake_tab.py` can compare candidates, the selected path and relative state when the planning messages are available. It also provides recording controls. The screenshot shows the localization page. The other panels are documented from source.

## Integration and attribution

| Workstream | Information brought into the consoles |
| --- | --- |
| [Perception](../perception/README.md) | Session map, centerline alignment, pose, scan agreement, quality indicators and peer visualization |
| [Control](../control/README.md) | Chassis telemetry, tracking state and radio transport with link diagnostics |
| [Planning](../planning/README.md) | Rear-car route assets, relative state, feasible candidates, selected path and decisions |

The lead workspace contains `car_console` and the rear workspace contains `car_gui`. The [joint presentation and journals](../research/2026-fall-technical-summary.md#team-records) establish functional contributions. The available snapshot history cannot assign individual widget authorship.

## Verification limits

The December 10 record includes a localization abort after repeated requests and a status light that could stay green. Whether both issues were resolved in the successful deployment remains unknown. This review compared files and screenshots only. It did not start either application or verify runtime behavior. [Open validation](../research/2026-12-10-research-journal.md#open-validation)
