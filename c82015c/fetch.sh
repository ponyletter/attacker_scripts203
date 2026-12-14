#!/bin/bash
u="$1"; f="/root/c82015c/$(basename "$u")"
[ -s "$f" ] && exit 0
curl -s --retry 2 --retry-delay 1 --max-time 30 -o "$f" "$u" || rm -f "$f"
