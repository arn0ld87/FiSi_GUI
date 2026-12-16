#!/usr/bin/env bash
# Installs the tools the PDF export tests need on a GitHub runner (Ubuntu, x86_64):
# Pandoc and Typst in fixed versions, each checked against its SHA-256 before use.
# The font (Carlito) ships with the skill in assets/fonts. To update a tool: change
# version and checksum together; the checksum is the asset digest of the release on GitHub.
set -euo pipefail

PANDOC_VERSION="3.14"
PANDOC_SHA256="dedb81f20345b76d7168ba551d90abceb707977fece789a79874094fe3833915"
TYPST_VERSION="0.15.1"
TYPST_SHA256="a6d077d0a95eed5a2eba715b2dae06be954f624ccbf85758a03f389ded33118c"

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

fetch() { # url sha256 target
  curl --fail --silent --show-error --location --proto '=https' --tlsv1.2 -o "$3" "$1"
  echo "$2  $3" | sha256sum --check --quiet
}

sudo apt-get update -qq
sudo apt-get install -y -qq poppler-utils zip

fetch "https://github.com/jgm/pandoc/releases/download/${PANDOC_VERSION}/pandoc-${PANDOC_VERSION}-1-amd64.deb" \
  "$PANDOC_SHA256" "$tmp/pandoc.deb"
sudo dpkg -i "$tmp/pandoc.deb" >/dev/null

fetch "https://github.com/typst/typst/releases/download/v${TYPST_VERSION}/typst-x86_64-unknown-linux-musl.tar.xz" \
  "$TYPST_SHA256" "$tmp/typst.tar.xz"
tar -xJf "$tmp/typst.tar.xz" -C "$tmp"
sudo install -m 755 "$tmp/typst-x86_64-unknown-linux-musl/typst" /usr/local/bin/typst

pandoc --version | head -1
typst --version
