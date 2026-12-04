#!/bin/bash
# S2S credential revert detector: ONE auth attempt per hour on blackbox 2225.
# Stops and reports the moment auth succeeds (rotation reverted).
for i in $(seq 1 12); do
  OUT=$(timeout 45 ssh -o StrictHostKeyChecking=accept-new -o ConnectTimeout=20 \
    -o HostKeyAlgorithms=+ssh-rsa,ssh-dss \
    -o KexAlgorithms=+diffie-hellman-group1-sha1,diffie-hellman-group14-sha1,diffie-hellman-group-exchange-sha1 \
    -o PubkeyAuthentication=no level1@blackbox.smashthestack.org -p 2225 \
    "echo REVERT-CONFIRMED \$(id -u); ls /dev/shm/ 2>/dev/null; cat /dev/shm/win.txt 2>/dev/null" <<< "level1" 2>&1)
  if echo "$OUT" | grep -q "REVERT-CONFIRMED"; then
    echo "=== CREDS REVERTED (probe $i, $(date -u +%H:%MZ)) ==="
    echo "$OUT"
    exit 0
  fi
  echo "$(date -u +%H:%MZ) probe $i: $(echo "$OUT" | tail -1)"
  sleep 3600
done
echo "12h watch elapsed, no revert"
exit 1
