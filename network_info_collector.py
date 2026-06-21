"""
Network Information Collector

Main entry point for collecting:
- System Information
- Network Information
- JSON Report Generation
"""

from collector.system_info import get_system_info
from collector.network_info import get_network_info
from collector.report_generator import save_report


def display_results(system_info, network_info):
    """Display collected information in a readable format."""

    print("\n" + "=" * 50)
    print("      Network Information Collector")
    print("=" * 50)

    print(f"\nHostname: {system_info['hostname']}")
    print(f"Operating System: {system_info['os']}")
    print(f"OS Version: {system_info['os_version']}")
    print(f"Machine Architecture: {system_info['architecture']}")

    print(f"\nLocal IP Address: {network_info['local_ip']}")
    print(f"MAC Address: {network_info['mac_address']}")

    print("\nNetwork Interfaces:")

    for interface, addresses in network_info["interfaces"].items():
        print(f"\n{interface}")

        for addr in addresses:
            print(f"  - {addr}")

    print("\n" + "=" * 50)


def main():
    """Main program."""

    system_info = get_system_info()
    network_info = get_network_info()

    report_data = {
        "system_information": system_info,
        "network_information": network_info
    }

    save_report(report_data)

    display_results(system_info, network_info)

    print("\nReport saved successfully:")
    print("reports/network_report.json")


if __name__ == "__main__":
    main()