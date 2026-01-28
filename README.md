# AI-SRE Real System Monitor

## Overview
This tool monitors system CPU and memory usage in real-time, logging info and alerting on threshold breaches. It uses Python to collect system stats, analyze, log, and send alerts.

## Architecture
- Python script polls system metrics
- Logs info and warnings
- Alerts on high CPU/mem usage

## Flow
graph TD;
  Start --> CollectMetrics;
  CollectMetrics --> AnalyzeMetrics;
  AnalyzeMetrics --> LogData;
  LogData --> AlertIfNecessary;
  AlertIfNecessary --> WaitAndRepeat;
  WaitAndRepeat --> CollectMetrics;

## Usage

1. Install psutil: `pip install psutil`
2. Run: `python monitor.py --interval 5 --cpu-threshold 80 --mem-threshold 70`
3. Check `system_monitor.log` for logs.

## References
- [psutil documentation](https://psutil.readthedocs.io/en/latest/)

