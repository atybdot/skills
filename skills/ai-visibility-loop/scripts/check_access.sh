#!/usr/bin/env bash
# Check whether AI crawlers can reach and read a site.
#
#   check_access.sh access https://example.com [/pricing /docs ...]
#       Status code per bot user agent per path, plus the AI bot rules in robots.txt.
#   check_access.sh raw https://example.com /pricing 'per month|\$[0-9]+|free plan'
#       Does the pattern appear in the raw HTML, the way a crawler without JavaScript sees it?
#   check_access.sh logs access.log
#       Requests, status codes and top paths for AI bots in a combined-format access log.
#
# Bot names change. Check each vendor's current crawler documentation before you rely on this list.
# A user agent string is not proof of identity, and CDNs that verify the source IP can reject
# a fake user agent sent from your own machine. A 403 here means "blocked for this request",
# so confirm with server logs which bots the site really serves.

set -u

BOTS=(GPTBot OAI-SearchBot ChatGPT-User ClaudeBot Claude-SearchBot Claude-User
      PerplexityBot Perplexity-User Googlebot Bingbot)
# robots.txt tokens that have no crawler of their own. Check robots.txt only.
ROBOTS_ONLY=(Google-Extended Applebot-Extended CCBot)
BROWSER_UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"

status() { curl -s -o /dev/null -L --max-time 20 -w "%{http_code}" -A "$1" "$2"; }

cmd_access() {
  local base="${1:?usage: access BASE_URL [PATH...]}"; shift
  base="${base%/}"
  local paths=("$@"); [ ${#paths[@]} -eq 0 ] && paths=("/")

  echo "## robots.txt rules that name AI bots"
  local robots; robots=$(curl -s --max-time 20 -A "$BROWSER_UA" "$base/robots.txt")
  if [ -z "$robots" ]; then echo "No robots.txt found or the fetch failed."; else
    local pat; pat=$(IFS='|'; echo "${BOTS[*]}|${ROBOTS_ONLY[*]}")
    echo "$robots" | grep -iE -A3 "^user-agent:.*($pat)" || echo "No rule names an AI bot. The wildcard rules apply."
    echo; echo "Wildcard rules:"
    echo "$robots" | awk 'BEGIN{IGNORECASE=1} /^[Uu]ser-agent:[ \t]*\*/{on=1;print;next} on&&/^[ \t\r]*$/{on=0} on{print}'
    echo "$robots" | grep -qiE '^user-agent:[[:space:]]*\*' || echo "none"
  fi
  echo; echo "## Status per user agent"
  printf "%-18s" "agent"; for p in "${paths[@]}"; do printf "%-14s" "$p"; done; echo
  local base_codes=() i
  printf "%-18s" "browser(baseline)"
  for i in "${!paths[@]}"; do c=$(status "$BROWSER_UA" "$base${paths[$i]}"); base_codes[$i]=$c; printf "%-14s" "$c"; done; echo
  for bot in "${BOTS[@]}"; do
    printf "%-18s" "$bot"
    for i in "${!paths[@]}"; do
      c=$(status "Mozilla/5.0 (compatible; $bot/1.0)" "$base${paths[$i]}")
      flag=""; [ "$c" != "${base_codes[$i]}" ] && flag="*"
      printf "%-14s" "$c$flag"
    done; echo
  done
  echo; echo "* differs from the browser baseline. Look at the CDN or firewall rule behind it."
}

cmd_raw() {
  local base="${1:?usage: raw BASE_URL PATH PATTERN}" path="${2:?missing PATH}" pat="${3:?missing PATTERN}"
  local html text
  html=$(curl -s -L --max-time 20 -A "$BROWSER_UA" "${base%/}$path")
  echo "Fetched $(printf %s "$html" | wc -c | tr -d ' ') bytes of raw HTML from ${base%/}$path"
  # Strip script and style blocks and tags, so text that only a script writes does not count.
  text=$(printf %s "$html" | perl -0777 -pe 's/<script\b.*?<\/script>//gis; s/<style\b.*?<\/style>//gis; s/<[^>]+>/ /g; s/\s+/ /g')
  if printf %s "$text" | grep -qiE "$pat"; then
    echo "FOUND in the visible text of the raw HTML. Context:"
    printf %s "$text" | grep -iE -o ".{0,60}($pat).{0,60}" | head -10
  else
    echo "NOT FOUND in the visible text of the raw HTML. A crawler that does not run JavaScript cannot see it."
    echo "Move the fact into server-rendered HTML text or a table."
  fi
}

cmd_logs() {
  local log="${1:?usage: logs access.log}"
  [ -f "$log" ] || { echo "No such file: $log"; exit 1; }
  echo "Assumes combined log format, where field 7 is the path and field 9 the status."
  local pat; pat=$(IFS='|'; echo "${BOTS[*]}")
  echo; echo "## Requests and status codes per bot"
  for bot in "${BOTS[@]}"; do
    n=$(grep -ic "$bot" "$log")
    [ "$n" -eq 0 ] && continue
    echo "$bot  total=$n  statuses: $(grep -i "$bot" "$log" | awk '{print $9}' | sort | uniq -c | sort -rn | awk '{printf "%s x%s  ", $2, $1}')"
  done
  echo; echo "## Top 30 paths requested by AI bots"
  grep -iE "$pat" "$log" | awk '{print $7}' | sort | uniq -c | sort -rn | head -30
  echo; echo "## Failed AI bot requests, status 4xx and 5xx"
  grep -iE "$pat" "$log" | awk '$9 ~ /^[45]/ {print $9, $7}' | sort | uniq -c | sort -rn | head -20
}

case "${1:-}" in
  access) shift; cmd_access "$@";;
  raw)    shift; cmd_raw "$@";;
  logs)   shift; cmd_logs "$@";;
  *) sed -n '2,13p' "$0"; exit 1;;
esac
