# cpustat

A small desktop monitor for live CPU and memory usage, with a compact rolling graph and configurable refresh interval.

## Features

- CPU and memory utilization sampled with `psutil`
- 60-sample graph for both metrics
- Adjustable refresh interval from 0.5 to 10 seconds
- No telemetry or remote connections

## Requirements

Python 3.9 or newer, Tkinter, and `psutil`.

## Installation

```bash
python -m pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Change the refresh interval in the window. Close the window to stop sampling.

## Migration note

This replaces the previous `Immortal-Softwares` project with a local CPU and memory monitor. Existing commits remain in history. Historical release assets are unchanged and require separate review before use.

## Author

Astafofo — [GitHub](https://github.com/astafofo) · [Website](https://astafofo-site.vercel.app)
