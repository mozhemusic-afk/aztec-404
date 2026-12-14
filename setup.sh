#!/usr/bin/env bash
# Animasyon film araç setini kurar (Ubuntu/Debian). Tekrar çalıştırmak güvenlidir.
set -euo pipefail
cd "$(dirname "$0")"

SUDO=""; [ "$(id -u)" -ne 0 ] && SUDO="sudo"
$SUDO apt-get update -qq
$SUDO env DEBIAN_FRONTEND=noninteractive apt-get install -y -qq \
  ffmpeg blender libcairo2-dev libpango1.0-dev pkg-config python3-venv

[ -d .venv ] || python3 -m venv .venv
.venv/bin/pip install -q --upgrade pip
.venv/bin/pip install -q -r requirements.txt

(cd remotion-2d && npm install)

echo "Kurulum tamam: blender $(blender --version | head -1 | cut -d' ' -f2), manim, moviepy, remotion, ffmpeg"
