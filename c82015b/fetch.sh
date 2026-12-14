#!/bin/bash
u="$1"
f="/root/c82015b/$(basename "$u")"
curl -s --max-time 25 -o "$f" "$u" || rm -f "$f"
if grep -q -e "863506" -e "gitlab-organization" -e "gitlabOrganization" -e "git-connections/authori" -e "organization-authori" "$f" 2>/dev/null; then echo "HIT $u"; else rm -f "$f"; fi
