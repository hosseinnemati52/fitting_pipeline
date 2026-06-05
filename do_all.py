# -*- coding: utf-8 -*-
"""
Created on Fri Jun  5 14:50:43 2026

@author: Nemat002
"""

import subprocess
import sys
import time

scripts = [
    "mask.py",
    "format_changer.py",
    "fitter.py",
    "all_plotter.py",
    "Delta_plotter.py"
]

for i, script in enumerate(scripts):
    print(f"Starting {script}...")

    subprocess.run(
        [sys.executable, script],
        check=True
    )

    print(f"Finished {script}")

    # Wait 10 seconds before the next script
    if i < len(scripts) - 1:
        print("Waiting 10 seconds...")
        time.sleep(10)

print("All scripts completed.")