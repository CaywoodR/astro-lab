#!/usr/bin/env bash
set -euo pipefail

NR_SOFTWARE="${NR_SOFTWARE:-$HOME/nr-software}"
ET_RELEASE="${ET_RELEASE:-ET_2025_05}"

mkdir -p "$NR_SOFTWARE"
cd "$NR_SOFTWARE"

if [[ -d Cactus ]]; then
    echo "Cactus already exists at: $NR_SOFTWARE/Cactus"
    echo "No download performed."
    exit 0
fi

curl -kLO "https://raw.githubusercontent.com/gridaphobe/CRL/${ET_RELEASE}/GetComponents"
chmod a+x GetComponents

./GetComponents --shallow \
  "https://bitbucket.org/einsteintoolkit/manifest/raw/${ET_RELEASE}/einsteintoolkit.th"

echo
echo "Einstein Toolkit downloaded to: $NR_SOFTWARE/Cactus"
