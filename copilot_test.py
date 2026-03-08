#!/usr/bin/env python3
"""
Script to display system uptime
"""
import subprocess
import platform

def get_system_uptime():
    """Get system uptime based on the operating system"""
    try:
        if platform.system() == "Windows":
            # For Windows systems
            result = subprocess.run(
                ["powershell", "-Command", "Get-WmiObject win32_operatingsystem | Select-Object @{LABEL='LastBootUpTime';EXPRESSION={$_.ConvertToDateTime($_.LastBootUpTime)}}"],
                capture_output=True,
                text=True
            )
            print("Last Boot Time:", result.stdout.strip())
        else:
            # For Linux/Mac systems
            result = subprocess.run(["uptime"], capture_output=True, text=True)
            print("System Uptime:", result.stdout.strip())
    except Exception as e:
        print(f"Error retrieving uptime: {e}")

if __name__ == "__main__":
    get_system_uptime()