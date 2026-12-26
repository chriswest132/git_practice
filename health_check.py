#!/usr/bin/env python3

cpu_usage = 85
memory_usage = 92

if cpu_usage >= 80:
    print("WARNING: High CPU usage")
else:
    print("CPU healthy")

if memory_usage >= 90:
    print("WARNING: High memory usage")
else:
    print("Memory healthy")