#!/usr/bin/env python3
import json
import os

STATUS_FILE = os.path.expanduser("~/Programming/easyeffects-switcher/status.json")
CONFIG_FILE = os.path.expanduser("~/Programming/easyeffects-switcher/config.json")
STATE_FILE = "/dev/shm/conky_media_scroll_state.json"

def get_switcher_enabled():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r") as f:
                data = json.load(f)
                return data.get("enabled", True)
        except Exception:
            pass
    return True

def write_shm(filename, content):
    try:
        with open(os.path.join("/dev/shm", filename), "w") as f:
            f.write(content)
    except Exception:
        pass

def remove_shm(filename):
    path = os.path.join("/dev/shm", filename)
    if os.path.exists(path):
        try:
            os.remove(path)
        except Exception:
            pass

def main():
    switcher_str = "${color4}[ON]" if get_switcher_enabled() else "${color5}[OFF]"
    write_shm("conky_switcher_status", switcher_str)

    if not os.path.exists(STATUS_FILE):
        write_shm("conky_media_player", "Inactive")
        write_shm("conky_media_preset", "None")
        remove_shm("conky_media_title")
        remove_shm("conky_media_artist")
        remove_shm("conky_media_scroll_state.json")
        return

    try:
        with open(STATUS_FILE, "r") as f:
            data = json.load(f)
    except Exception:
        write_shm("conky_media_player", "Error")
        write_shm("conky_media_preset", "None")
        remove_shm("conky_media_title")
        remove_shm("conky_media_artist")
        remove_shm("conky_media_scroll_state.json")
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
        remove_shm("conky_media_scroll_state.json")
        return

    # Clean up quotes from title and artist
    if title:
        if (title.startswith('"') and title.endswith('"')) or (title.startswith("'") and title.endswith("'")):
            title = title[1:-1]
    if artist:
        if (artist.startswith('"') and artist.endswith('"')) or (artist.startswith("'") and artist.endswith("'")):
            artist = artist[1:-1]

    # Load scroll state
    state = {"title": "", "title_offset": 0, "artist": "", "artist_offset": 0}
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, "r") as f:
                state = json.load(f)
        except Exception:
            pass

    # Update title scroll state
    if title:
        if state.get("title") == title:
            # Increment offset
            offset = state.get("title_offset", 0) + 2
            # Wrap around if reached the end of padded string
            if offset >= len(title) + 3:
                offset = 0
            state["title_offset"] = offset
        else:
            state["title"] = title
            state["title_offset"] = 0
    else:
        state["title"] = ""
        state["title_offset"] = 0

    # Update artist scroll state
    if artist:
        if state.get("artist") == artist:
            offset = state.get("artist_offset", 0) + 2
            if offset >= len(artist) + 3:
                offset = 0
            state["artist_offset"] = offset
        else:
            state["artist"] = artist
            state["artist_offset"] = 0
    else:
        state["artist"] = ""
        state["artist_offset"] = 0

    # Save state
    try:
        with open(STATE_FILE, "w") as f:
            json.dump(state, f)
    except Exception:
        pass

    # Write player and preset
    clean_player = player.split(".instance")[0].capitalize()
    status_label = f" [{status}]" if status else ""
    header = f"{clean_player}{status_label}"
    write_shm("conky_media_player", header)
    write_shm("conky_media_preset", preset if preset else "None")

    # Format and write title
    if title:
        if len(title) > 20:
            padded_title = title + "   "
            extended_title = padded_title + padded_title
            offset = state["title_offset"]
            sliced_title = extended_title[offset : offset + 20]
        else:
            sliced_title = title
        write_shm("conky_media_title", sliced_title)
    else:
        remove_shm("conky_media_title")

    # Format and write artist
    if artist:
        if len(artist) > 20:
            padded_artist = artist + "   "
            extended_artist = padded_artist + padded_artist
            offset = state["artist_offset"]
            sliced_artist = extended_artist[offset : offset + 20]
        else:
            sliced_artist = artist
        write_shm("conky_media_artist", sliced_artist)
    else:
        remove_shm("conky_media_artist")

if __name__ == "__main__":
    main()
