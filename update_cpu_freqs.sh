#!/bin/bash
MAX_FREQ=4951000
for i in {0..11}; do
  CUR_FREQ=$(cat "/sys/devices/system/cpu/cpu${i}/cpufreq/scaling_cur_freq" 2>/dev/null || echo 0)
  GHZ_VAL=$(awk -v f="$CUR_FREQ" 'BEGIN { printf "%.2f", f/1000000 }')
  PCT_VAL=$(( CUR_FREQ * 100 / MAX_FREQ ))
  
  echo "$GHZ_VAL" > "/dev/shm/cpu_freq_${i}_ghz"
  echo "$PCT_VAL" > "/dev/shm/cpu_freq_${i}_pct"
done
