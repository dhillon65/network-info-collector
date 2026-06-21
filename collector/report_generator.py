"""
Report Generator Module

Creates and saves collected information
to a JSON report.
"""

import json
from pathlib import Path


REPORTS_DIR = Path("reports")
REPORT_FILE = REPORTS_DIR / "network_report.json"


def save_report(data):
    """
    Save collected data to a JSON file.

    Args:
        data (dict): System and network information.
    """

    try:
        # Create reports directory if it doesn't exist
        REPORTS_DIR.mkdir(exist_ok=True)

        with open(REPORT_FILE, "w", encoding="utf-8") as report:
            json.dump(data, report, indent=4)

    except Exception as error:
        print(f"Error saving report: {error}")