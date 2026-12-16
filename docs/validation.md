# Experimental validation

Source: chapter 6 of the thesis, printed pages 64–72. Results are historical reported observations, not newly measured data.

| Test | Procedure | Reported observation | Limitation |
|---|---|---|---|
| Road driving | 100 m straight course | Generally stable propulsion and control | Minor deviation and surface irregularities |
| GNSS | Five designated positions; tests started after more than 15 satellites were received | Position error approximately 1–2 m | Individual measurements and reference-survey data unavailable |
| RC communication | Available test distance of about 160 m | No obvious interruption or latency | Not a maximum-range measurement; no quantified latency |
| Manual obstacle manoeuvring | Operator-controlled figure-eight around two obstacles | Responsive steering | Not automatic obstacle avoidance |
| Autonomous cruising | Uploaded waypoint mission; planned and actual routes compared in QGroundControl | Waypoint navigation and return demonstrated | Turning deviations, intermittent steering and limited tracking precision |

## Interpretation

The prototype demonstrated basic system integration and mission execution, but the evidence does not establish production reliability or statistically characterised navigation accuracy. No raw telemetry logs, individual error observations or repeated-trial dataset survive. Accordingly, RMSE, confidence intervals and formal reliability estimates cannot be calculated from the retained material.

## Future validation (proposed, not performed)

- Retain timestamped telemetry and independent position references.
- Measure cross-track error, waypoint completion rate and turning performance.
- Record repeated trials with documented environmental conditions.
- Independently verify motor-output fail-safe behaviour.
