import paramiko
import psutil
import subprocess
import logging

from config import SERVERS

from concurrent.futures import ThreadPoolExecutor

def ssh_command(host: str, user: str, passwd: str, command: str) -> str:
    try:
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        client.connect(host, username=user, password=passwd, timeout=5)

        _,stdout,_ = client.exec_command(command)

        result = stdout.read().decode().strip()

        return result

    except Exception as e:

        logging.error(f"SSH Errore su {host}: {e}")

        return f"❌ {host}: {e}"

def get_local_stats() -> str:
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    temp = subprocess.run(['vcgencmd', 'measure_temp'],
                         capture_output=True, text=True).stdout.strip()
    uptime = subprocess.run(['uptime', '-p'],
                         capture_output=True, text=True).stdout.strip()

    return (
        f"🖥️ <b>Local Server</b>\n"
        f"CPU: {cpu}%\n"
        f"RAM: {ram.percent}% ({ram.used // 1024**2}MB / {ram.total // 1024**2}MB)\n"
        f"Disco: {disk.percent}% ({disk.used // 1024**3}GB / {disk.total // 1024**3}GB)\n"
        f"Temp: {temp}\n"
        f"Uptime: {uptime}")

def get_remote_stats(name: str, host: str, user: str, password: str, mount: str = "") -> str:
    try:
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        client.connect(host, username=user, password=password, timeout=5)

        commands = {
            "cpu": "top -bn1 | grep 'Cpu(s)' | awk '{print $2}'",
            "ram": "free -m | awk 'NR==2{printf \"%s/%s MB\", $3,$2}'",
            "disk": "df -h / | awk 'NR==2{print $3\"/\"$2\" (\"$5\")\"}'",
            "uptime": "uptime -p"
        }

        if mount:
            commands["external_disk"] = "df -h " + mount + " | awk 'NR==2{print $3\"/\"$2\" (\"$5\")\"}'"

        results = {}
        for key, cmd in commands.items():
            _, stdout, _ = client.exec_command(cmd)
            results[key] = stdout.read().decode().strip()

        client.close()

        output = (
            f"🖥️ <b>{name}</b>\n"
            f"CPU: {results['cpu']}%\n"
            f"RAM: {results['ram']}\n"
            f"Disco: {results['disk']}\n"
            f"Uptime: {results['uptime']}"
        )

        if mount:
            output += f"\nSSD: {results['external_disk']}"

        return output
    except Exception as e:
        return f"❌ {name} non raggiungibile: {e}"

def get_all_stats() -> str:
    results = []

    results.append(get_local_stats())

    with ThreadPoolExecutor() as executor:
        futures = {
            executor.submit(get_remote_stats, name, data["host"], data["user"], data["password"], data.get("mount", ""))
            for name, data in SERVERS.items()
        }
        for future in futures:
            results.append(future.result())
