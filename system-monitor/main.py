import platform
import sys
import os

hostname = platform.node()
platformName = sys.platform
kernelVersion = platform.release()

architecture = platform.architecture()[0]
system = platform.system()
machine = platform.machine()
node = platform.node()
dist = platform.freedesktop_os_release()
info = dist['NAME']
name = dist['PRETTY_NAME']
fullVersion = dist['DEBIAN_VERSION_FULL']
versionCodeName = dist['VERSION_CODENAME']

cpuCount = os.cpu_count()
pageSize = os.sysconf("SC_PAGE_SIZE")
physicalPages = os.sysconf("SC_PHYS_PAGES")

totalBytes = pageSize * physicalPages
totalGB = totalBytes / (1024**3)

print(f"Hostname: {hostname}")
print(f"Platform: {platformName}")
print(f"Kernel version: {kernelVersion}")
print(f"Architecture: {architecture}")
print(f"    System: {system}")
print(f"    Machine: {machine}")
print(f"    Node: {node}")
print(f"    Distribution:")
print(f"        - info: {info}")
print(f"        - name: {name}")
print(f"        - full version: {fullVersion}")
print(f"        - version codename: {versionCodeName}")
print(f"CPU cores count: {cpuCount}")
print(f"Total Memory (RAM): {totalBytes} bytes ({totalGB:.2f} GiB)")

def get_device_model():
    path = "/proc/device-tree/model"
    
    if os.path.exists(path):
        try:
            with open(path, "r") as file:
                model = file.read()
                return model
        except PermissionError:
            return "Info not found"
        
def get_device_up_time():
    path = "/proc/uptime"
    
    if os.path.exists(path):
        try:
            with open(path, "r") as file:
                model = file.read()
                times = model.split()
                timeSinceLastBootMinutes = int(float(times[0])/60)
                timeSinceLastBootSeconds = int(float(times[0])%60)
                totalIdleTimeMinutes = int(float(times[1])/60)
                totalIdleTimeSeconds = int(float(times[1])%60)
                return [[timeSinceLastBootMinutes, timeSinceLastBootSeconds], [totalIdleTimeMinutes, totalIdleTimeSeconds]]
        except:
            return []
        
print(f"Device model name: {get_device_model()}")
print(f"Device uptime:")
deviceUpTime = get_device_up_time()
print(f"    Time since last boot: {deviceUpTime[0][0]} minutes and {deviceUpTime[0][1]} seconds")
print(f"    Total idle time: {deviceUpTime[1][0]} minutes and {deviceUpTime[1][1]} seconds")