#!/bin/sh
# Download the pinned Tailwind CSS standalone CLI and verify its checksum (ADR-018).
# Usage: install_tailwind.sh <destination> [architecture: amd64|arm64]
set -eu

TAILWIND_VERSION="v4.3.5"
SHA256_AMD64="e47695cee3f0d90623a91f3939b08bdee610eb5ad99340adff9d4145b284d6cc"
SHA256_ARM64="ffcd0d21dbd7c605dc12743ff0c0b47debc963c86b399674084c1c8f2c96ecad"

destination="${1:?destination path required}"
arch="${2:-$(uname -m)}"

case "$arch" in
  amd64 | x86_64) asset="tailwindcss-linux-x64"; checksum="$SHA256_AMD64" ;;
  arm64 | aarch64) asset="tailwindcss-linux-arm64"; checksum="$SHA256_ARM64" ;;
  *) echo "Unsupported architecture: $arch" >&2; exit 1 ;;
esac

url="https://github.com/tailwindlabs/tailwindcss/releases/download/${TAILWIND_VERSION}/${asset}"
python3 -c 'import sys, urllib.request; urllib.request.urlretrieve(sys.argv[1], sys.argv[2])' "$url" "$destination"
echo "${checksum}  ${destination}" | sha256sum -c -
chmod +x "$destination"
