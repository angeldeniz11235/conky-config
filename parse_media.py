#!/usr/bin/env python3
import json
import os

STATUS_FILE = "/home/wh0/Programming/easyeffects-switcher/status.json"

def main():
    if not os.path.exists(STATUS_FILE):
        print("${font IBM Plex Mono:size=11}${color grey}Media $alignr${color}Inactive")
        return

    try:
        with open(STATUS_FILE, "r") as f:
            data = json.load(f)
    except Exception:
        print("${font IBM Plex Mono:size=11}${color grey}Media $alignr${color}Error loading status")
        return

    player = data.get("player", "")
    status = data.get("playback_status", "Stopped")
    title = data.get("title", "")
    artist = data.get("artist", "")
    preset = data.get("preset", "")

    if status == "Stopped" or not player:
        print("${font IBM Plex Mono:size=11}${color grey}Media $alignr${color}Inactive")
        print("${font IBM Plex Mono:size=10.5}${color grey}Preset: $alignr${color}" + (preset if preset else "None"))
        return

    # Header with Player and Status
    status_label = f" [{status}]" if status else ""
    header = f"{player.capitalize()}{status_label}"
    print(f"${{font IBM Plex Mono:size=11}}${{color grey}}Media $alignr${{color}}{header}")

    # Song Info (Title & Artist)
    if title:
        # Truncate title/artist if they are too long for the conky window (maximum_width = 260)
        display_title = title if len(title) <= 22 else title[:20] + ".."
        print(f"${{font IBM Plex Mono:size=10.5}}${{color grey}}Track: $alignr${{color}}{display_title}")
    if artist:
        display_artist = artist if len(artist) <= 22 else artist[:20] + ".."
        print(f"${{font IBM Plex Mono:size=10.5}}${{color grey}}Artist: $alignr${{color}}{display_artist}")

    # Preset Info
    print(f"${{font IBM Plex Mono:size=10.5}}${{color grey}}Preset: $alignr${{color #50fa7b}}{preset if preset else 'None'}")

if __name__ == "__main__":
    main()
