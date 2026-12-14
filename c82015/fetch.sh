#!/bin/bash
u="$1"
f="/root/c82015/$(basename "$u")"
curl -s --max-time 25 -o "$f" "$u" || rm -f "$f"
if grep -q -e "authenticateGitlabOrganization" -e "oauth/authorize" -e "redirect_uri" "$f" 2>/dev/null; then echo "HIT $u"; else rm -f "$f"; fi
