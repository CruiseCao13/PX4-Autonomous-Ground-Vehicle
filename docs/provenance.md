# Archive provenance

Original academic work: *基于 PX4 的无人车系统设计与实现* (Design and Implementation of a PX4-Based Unmanned Ground Vehicle System), Xihua University, completed 23 May 2025.

This repository was assembled retrospectively in December 2026. Git commit dates reflect the actual archive creation, not the original project dates.

| Material | Status |
|---|---|
| Technical design and validation documents | Summarised from thesis chapters |
| Arduino sketch | Transcribed from Appendix 1; final closing brace inferred |
| Waypoint CSV | Six planned coordinates transcribed from Appendix 2 |
| Python plotting code | Later reconstruction of Appendix 2; longitude scaling corrected by cosine of reference latitude; CLI added |
| QGroundControl plan | Reconstructed JSON from Appendix 3 |
| Full thesis | Retained outside this public repository because it contains personal identifiers and publication considerations |
| Firmware workspace, raw logs, original ROS project | Not available |

The planned waypoints are not observed trajectory samples. Historical files do not establish current compatibility, safety or reproducibility. No synthetic experimental data have been represented as original measurements.

To plot the planned route with Python, install dependencies using `python -m pip install -r requirements.txt` and run `python analysis/plot_waypoints.py`. This workflow has not yet been executed against a local environment during archiving.
