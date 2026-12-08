#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if [ ! -f firmware/src/dsp/amb.h ]; then echo 'Extract this overlay into the original fm1-amb-1.2 directory first.'; exit 1; fi
if [ ! -x "${JIELI_TOOLCHAIN:-$HOME/.jieli/toolchain}/pi32v2/bin/clang" ]; then bash tools/get_toolchain.sh; fi
if [ ! -d "${AC79_SDK:-$HOME/fw-AC79_AIoT_SDK}" ]; then git clone --depth 1 --branch AC79NN_SDK_V1.2.1_2023-12-13 https://gitee.com/Jieli-Tech/fw-AC79_AIoT_SDK.git "$HOME/fw-AC79_AIoT_SDK"; fi
bash build.sh --release 0.2-vesper
python3 tools/vesper_installer.py
printf '\nBuild complete. Do not flash until target checks and recovery have been reviewed.\n'
