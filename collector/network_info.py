"""
Network Information Module

Collects:
- Local IP Address
- MAC Address
- Network Interfaces
"""

import socket
import uuid
import psutil


def get_local_ip():
    """
    Get the primary local IP address.
    """

    try:
        hostname = socket.gethostname()
        return socket.gethostbyname(hostname)

    except Exception:
        return "Unable to determine"


def get_mac_address():
    """
    Get the MAC address of the system.
    """

    mac = uuid.getnode()

    mac_address = ":".join(
        f"{(mac >> elements) & 0xff:02x}"
        for elements in range(40, -1, -8)
    )

    return mac_address.upper()


def get_network_interfaces():
    """
    Retrieve all network interfaces and their addresses.
    """

    interfaces = {}

    try:
        interface_data = psutil.net_if_addrs()

        for interface_name, addresses in interface_data.items():
            interface_addresses = []

            for address in addresses:
                # IPv4 addresses
                if address.family == socket.AF_INET:
                    interface_addresses.append(
                        f"IPv4: {address.address}"
                    )

                # IPv6 addresses
                elif address.family == socket.AF_INET6:
                    interface_addresses.append(
                        f"IPv6: {address.address}"
                    )

            interfaces[interface_name] = interface_addresses

    except Exception as error:
        interfaces["error"] = [str(error)]

    return interfaces


def get_network_info():
    """
    Return all collected network information.
    """

    return {
        "local_ip": get_local_ip(),
        "mac_address": get_mac_address(),
        "interfaces": get_network_interfaces()
    }