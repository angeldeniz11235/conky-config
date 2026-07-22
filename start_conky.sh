#!/bin/bash
# Start Conky daemon
conky -c ~/.conkyrc -d

# Wait 2 seconds for Conky to render and obtain window geometry
sleep 2

# Start EasyEffects Switcher Toggle Widget if available
if [ -f "$HOME/Programming/easyeffects-switcher/toggle_widget.py" ]; then
    python3 "$HOME/Programming/easyeffects-switcher/toggle_widget.py" &
fi
