import psutil
import time
import logging
import argparse

logging.basicConfig(filename='system_monitor.log', level=logging.INFO,
    format='%(asctime)s %(levelname)s: %(message)s')

def check_metrics(cpu_threshold, mem_threshold):
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory().percent
    logging.info(f"CPU: {cpu}%, Memory: {mem}%")
    if cpu > cpu_threshold:
        logging.warning(f"High CPU usage detected: {cpu}%")
    if mem > mem_threshold:
        logging.warning(f"High Memory usage detected: {mem}%")

def main(interval, cpu_threshold, mem_threshold):
    while True:
        check_metrics(cpu_threshold, mem_threshold)
        time.sleep(interval)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Real system monitor")
    parser.add_argument('--interval', type=int, default=5, help='Polling interval in seconds')
    parser.add_argument('--cpu-threshold', type=int, default=80, help='CPU usage threshold')
    parser.add_argument('--mem-threshold', type=int, default=70, help='Memory usage threshold')
    args = parser.parse_args()
    main(args.interval, args.cpu_threshold, args.mem_threshold)
