#!/usr/bin/env python3
import json
import os

STATUS_FILE = "/home/wh0/Programming/easyeffects-switcher/status.json"

def write_shm(filename, content):
    try:
        with open(os.path.join("/dev/shm", filename), "w") as f:
            f.write(content)
    except Exception as e:
        pass

def remove_shm(filename):
    path = os.path.join("/dev/shm", filename)
    if os.path.exists(path):
        try:
            os.remove(path)
        except Exception:
            pass

def main():
    # Write empty/inactive files by default on error/missing
    if not os.path.exists(STATUS_FILE):
        write_shm("conky_media_player", "Inactive")
        write_shm("conky_media_preset", "None")
        remove_shm("conky_media_title")
        remove_shm("conky_media_artist")
        return

    try:
        with open(STATUS_FILE, "r") as f:
            data = json.load(f)
    except Exception:
        write_shm("conky_media_player", "Error")
        write_shm("conky_media_preset", "None")
        remove_shm("conky_media_title")
        remove_shm("conky_media_artist")
        return

    player = data.get("player", "")
    status = data.get("playback_status", "Stopped")
    title = data.get("title", "")
    artist = data.get("artist", "")
    preset = data.get("preset", "")

    if status == "Stopped" or not player:
        write_shm("conky_media_player", "Inactive")
        write_shm("conky_media_preset", preset if preset else "None")
        remove_shm("conky_media_title")
        remove_shm("conky_media_artist")
        return

    # Clean up player name
    clean_player = player.split(".instance")[0].capitalize()
    status_label = f" [{status}]" if status else ""
    header = f"{clean_player}{status_label}"
    write_shm("conky_media_player", header)
    write_shm("conky_media_preset", preset if preset else "None")

    # Song Info (Title)
    if title:
        # Strip outer quotes
        if (title.startswith('"') and title.endswith('"')) or (title.startswith("'") and title.endswith("'")):
            title = title[1:-1]
        if len(title) > 20:
            formatted_title = (title + "   ").replace(" ", "\xa0")
        else:
            formatted_title = title.replace(" ", "\xa0")
        write_shm("conky_media_title", formatted_title)
    else:
        remove_shm("conky_media_title")

    # Artist Info
    if artist:
        if len(artist) > 20:
            formatted_artist = (artist + "   ").replace(" ", "\xa0")
        else:
            formatted_artist = artist.replace(" ", "\xa0")
        write_shm("conky_media_artist", formatted_artist)
    else:
        remove_shm("conky_media_artist")

if __name__ == "__main__":
    main()
