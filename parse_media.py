#!/usr/bin/env python3
import json
import os

STATUS_FILE = "/home/wh0/Programming/easyeffects-switcher/status.json"

def main():
    if not os.path.exists(STATUS_FILE):
        print("${font IBM Plex Mono:size=11}${color1}Media $alignr${color0}Inactive")
        return

    try:
        with open(STATUS_FILE, "r") as f:
            data = json.load(f)
    except Exception:
        print("${font IBM Plex Mono:size=11}${color1}Media $alignr${color0}Error")
        return

    player = data.get("player", "")
    status = data.get("playback_status", "Stopped")
    title = data.get("title", "")
    artist = data.get("artist", "")
    preset = data.get("preset", "")

    if status == "Stopped" or not player:
        print("${font IBM Plex Mono:size=11}${color1}Media $alignr${color0}Inactive")
        print(f"${{font IBM Plex Mono:size=10.5}}${{color1}}Preset: $alignr${{color0}}{preset if preset else 'None'}")
        return

    # Clean up player name
    clean_player = player.split(".instance")[0].capitalize()
    status_label = f" [{status}]" if status else ""
    header = f"{clean_player}{status_label}"
    print(f"${{font IBM Plex Mono:size=11}}${{color1}}Media $alignr${{color2}}{header}")

    # Song Info (Title & Artist)
    if title:
        # Strip outer quotes
        if (title.startswith('"') and title.endswith('"')) or (title.startswith("'") and title.endswith("'")):
            title = title[1:-1]
        if len(title) > 20:
            padded_title = (title + "   ").replace(" ", "\xa0")
            print(f"${{font IBM Plex Mono:size=10.5}}${{color1}}Track: $alignr${{color0}}${{scroll 20 1 {padded_title}}}")
        else:
            print(f"${{font IBM Plex Mono:size=10.5}}${{color1}}Track: $alignr${{color0}}{title}")
            
    if artist:
        if len(artist) > 20:
            padded_artist = (artist + "   ").replace(" ", "\xa0")
            print(f"${{font IBM Plex Mono:size=10.5}}${{color1}}Artist: $alignr${{color0}}${{scroll 20 1 {padded_artist}}}")
        else:
            print(f"${{font IBM Plex Mono:size=10.5}}${{color1}}Artist: $alignr${{color0}}{artist}")

    # Preset Info
    print(f"${{font IBM Plex Mono:size=10.5}}${{color1}}Preset: $alignr${{color4}}{preset if preset else 'None'}")

if __name__ == "__main__":
    main()
