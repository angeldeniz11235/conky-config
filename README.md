# Conky System Monitor Configuration

A clean, modern, and dark-themed Conky system monitor configuration designed for Cinnamon (Muffin window manager) using the **IBM Plex Mono** font. It features real-time CPU core usage tracking, temperature monitoring, memory usage, disk utilization, and network speeds.

## Features

- **Window Layout**: Semi-transparent dark glass panel (`own_window_type = 'dock'`, `own_window_argb_value = 180`) pinned to the desktop layer, positioned at the top right of the primary display.
- **CPU Monitoring**:
  - Distro info, average CPU utilization graph, and CPU frequency.
  - Core temperature readings targeting the AMD CPU driver (`k10temp`) for `Tctl` (customizable).
  - Individual core usage percentages and aligned bars for 4 CPU cores (`C01` to `C04`, customizable).
- **RAM & Swap**: Memory usage visualization.
- **Filesystem**: Disk utilization for Root (`/`) and Home (`/home`).
- **Network**: Autodetecting active network interfaces (USB or Wi-Fi) showing SSID and up/down speed graphs.
- **Processes**: Top 5 CPU-consuming processes with PIDs.

## Hardware Compatibility & Customization

The files in this repository are currently configured for the active machine (**wh0-MS-7A38** running **Linux Mint 22**), which features:
- **CPU**: 4-core AMD Ryzen processor (tracks cores `C01` to `C04`).
- **Sensors**: AMD `k10temp` sensor reporting only `Tctl` (Tccd1/Tccd2 are disabled).

### Adapting to other hardware:
If you are deploying this configuration on a different machine:
1. **CPU Cores**: If your CPU has more or fewer than 4 cores, edit the `Core Usage` section in `conkyrc` to add or remove core lines (e.g., `cpu cpu1` to `cpu cpuN`).
2. **Temperature Sensors**: Check your available sensors by running the `sensors` command. Update the `CPU Temp` line in `conkyrc` to point to the correct driver and temp input (e.g., `${hwmon k10temp temp 1}`).


## Repository Contents

- `conkyrc`: The main configuration file.
- `install_conky.sh`: Installation script for dependencies.
- `update_cpu_freqs.sh`: Helper script (legacy) that polls individual core frequencies to `/dev/shm/` (not used by the current config as we use native Conky `%` tracking, but kept for reference).
- `conky.desktop`: Autostart file to run Conky on login.

## Installation

### 1. Install Dependencies
Run the installation script to install `conky-all`, `lm-sensors`, and the `fonts-ibm-plex` system fonts:
```bash
sudo ./install_conky.sh
```

### 2. Copy the Configuration
Copy the `conkyrc` file to your home directory:
```bash
cp conkyrc ~/.conkyrc
```

### 3. Configure Autostart
Copy the autostart entry to your user's autostart directory to launch Conky on login:
```bash
mkdir -p ~/.config/autostart
cp conky.desktop ~/.config/autostart/
```
*Note: Ensure the file path inside `~/.config/autostart/conky.desktop` correctly points to your user's home directory.*

## Running Conky Manually

To launch or restart Conky in the background:
```bash
killall conky
conky -c ~/.conkyrc -d
```
