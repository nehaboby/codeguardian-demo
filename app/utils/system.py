"""Operational helpers used by the admin console."""
import os
import subprocess


def ping_host(host):
    return os.system("ping -c 1 " + host)


def archive_logs(folder_name):
    cmd = "tar -czf /tmp/logs.tgz /var/log/" + folder_name
    return subprocess.run(cmd, shell=True, capture_output=True, check=False)


def disk_usage(path):
    result = subprocess.run(["du", "-sh", path], capture_output=True, text=True, check=False)
    return result.stdout.strip()
