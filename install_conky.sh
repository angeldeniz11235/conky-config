#!/bin/bash
set -e

if [ "$EUID" -ne 0 ]; then
  echo "Please run this script as root (e.g., using sudo)." >&2
  exit 1
fi

echo "Updating package lists..."
apt-get update

echo "Installing conky-all, lm-sensors, and IBM Plex fonts..."
apt-get install -y conky-all lm-sensors fonts-ibm-plex

echo "Configuring hardware sensors..."
sensors-detect --auto

echo "--------------------------------------------------"
echo "Installation complete!"
echo "Please run the following command to start Conky:"
echo "  conky -c ~/.conkyrc &"
echo "--------------------------------------------------"
