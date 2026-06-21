"""
System Information Module

Collects:
- Hostname
- Operating System
- OS Version
- Machine Architecture
"""

import platform
import socket


def get_system_info():
    """
    Collect system-related information.
    """

    return {
        "hostname": socket.gethostname(),
        "os": platform.system(),
        "os_version": platform.version(),
        "architecture": platform.machine()
    }