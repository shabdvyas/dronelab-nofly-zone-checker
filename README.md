# DroneLab No-Fly Zone Distance Checker

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)

Check a flight location against simulated restricted zones with buffer distances and verdicts.

## Features

- Simulated restricted-zone database (airports, sensitive sites)
- Distance from a point to every zone boundary
- Inside / caution-buffer / clear verdict per zone
- Nearest-zone summary and minimum safe offset direction
- Bearing to nearest zone centre for situational awareness

## How to run

```bash
python3 dronelab_nofly_zone_checker.py
```

No external dependencies — Python 3 standard library only. The script runs a built-in demo and prints its results.

## Author

Shabd Vyas — AI Engineer

- Website: https://shabdvyas.in
- LinkedIn: https://www.linkedin.com/in/shabdvyas
