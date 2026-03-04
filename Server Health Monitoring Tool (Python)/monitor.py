import psutil

def check_cpu():
    cpu = psutil.cpu_percent(interval=1)
    print(f"CPU Usage: {cpu}%")
    if cpu > 80:
        print("⚠High CPU Usage!")

def check_memory():
    memory = psutil.virtual_memory()
    print(f"Memory Usage: {memory.percent}%")
    if memory.percent > 80:
        print("⚠️High Memory Usage!")

def check_disk():
    disk = psutil.disk_usage('/')
    print(f"Disk Usage: {disk.percent}%")
    if disk.percent > 80:
        print("⚠️ Disk Almost Full!")

if __name__ == "__main__":
    print("🔍 System Health Check\n")
    check_cpu()
    check_memory()
    check_disk()                    