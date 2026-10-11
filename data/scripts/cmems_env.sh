#!/usr/bin/env bash
# Load Copernicus Marine credentials from the on-disk file into env vars.
# Values are NEVER printed. Source this before any `copernicusmarine` call.
#
# Why: the file-route auth in copernicusmarine 2.5.0 fails with
#   "Unicode decode error: 'utf-8' codec can't decode byte 0xb7 in position 1"
# The env-var route works. Env vars do not persist between shell invocations,
# so every copernicusmarine call must source this first.

CRED="$HOME/.copernicusmarine/.copernicusmarine-credentials"

if [ ! -f "$CRED" ]; then
  echo "FATAL: credentials file not found at $CRED" >&2
  return 1 2>/dev/null || exit 1
fi

export COPERNICUSMARINE_SERVICE_USERNAME="$(sed -n 's/^username=//p' "$CRED" | head -1 | tr -d '\r\n')"
export COPERNICUSMARINE_SERVICE_PASSWORD="$(sed -n 's/^password=//p' "$CRED" | head -1 | tr -d '\r\n')"

if [ -z "$COPERNICUSMARINE_SERVICE_USERNAME" ] || [ -z "$COPERNICUSMARINE_SERVICE_PASSWORD" ]; then
  echo "FATAL: could not parse credentials (empty user or pass)" >&2
  return 1 2>/dev/null || exit 1
fi

# never echo the values; only confirm they are loaded
echo "[creds] loaded: username=${#COPERNICUSMARINE_SERVICE_USERNAME} chars, password=${#COPERNICUSMARINE_SERVICE_PASSWORD} chars"
