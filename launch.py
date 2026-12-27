#!/usr/bin/env python3
"""
Study Timer Launcher
--------------------
Run this script to open the Study Timer web app in your default browser.

Usage:
    python3 launch.py
"""

import webbrowser
import os
import sys


def main():
    # Resolve the absolute path to timer.html (same directory as this script)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    html_file  = os.path.join(script_dir, "timer.html")

    if not os.path.exists(html_file):
        print(f"[ERROR] Could not find timer.html at: {html_file}")
        sys.exit(1)

    # Build a proper file:// URL (works on Linux, macOS, and Windows)
    file_url = "file://" + html_file

    print("─" * 50)
    print("  📚  Study Timer")
    print("─" * 50)
    print(f"  Opening: {file_url}")
    print("  Press Ctrl+C to exit this window.")
    print("─" * 50)

    # Open in the default system browser
    opened = webbrowser.open(file_url)

    if not opened:
        print("\n[WARNING] Could not open browser automatically.")
        print(f"  Please open this URL manually:\n  {file_url}")
    else:
        print("\n  ✅  Browser launched successfully!")


if __name__ == "__main__":
    main()
