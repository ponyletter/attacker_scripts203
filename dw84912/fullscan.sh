#!/bin/bash
for ip in 185.127.230.22 185.127.230.23 185.127.230.25 185.176.96.151 185.176.96.154; do
  nmap -sT -Pn -n --max-rate 150 -T3 --max-retries 1 --host-timeout 2400s -p- $ip -oN /root/dw84912/full_$ip.txt
done
echo DONE > /root/dw84912/fullscan.done
