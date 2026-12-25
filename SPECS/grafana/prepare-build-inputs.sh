#!/usr/bin/env bash
# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-License-Identifier: MulanPSL-2.0

set -euo pipefail

version=13.4.0
plugin_version=13.3.2
epoch=1796743754
test "$(go env GOVERSION)" = go1.27.4
output_dir=$(realpath "${1:?Supply an existing output directory}")
work=$(mktemp -d "$output_dir/grafana-inputs.XXXXXXXX")

download_verified() {
    local url=$1 file=$2 digest=$3
    curl --fail --location --silent --show-error "$url" -o "$work/$file"
    printf '%s  %s\n' "$digest" "$work/$file" | sha256sum --check
}

download_verified "https://codeload.github.com/grafana/grafana/tar.gz/refs/tags/v$version" \
    "grafana-$version.tar.gz" b1e8b23b2e5cfdc5979d122f305951803ae600c648f084f6d212461abe5d2b51
download_verified "https://codeload.github.com/grafana/grafana-prometheus-datasource/tar.gz/refs/tags/v$plugin_version" \
    "grafana-prometheus-datasource-$plugin_version.tar.gz" dd423923f7b1ea63f24dd02742cd3d459a9b255b6bdb1b6d5085d141aef96476
download_verified "https://github.com/grafana/grafana/releases/download/v$version/grafana_${version}_47910217634_linux_amd64.rpm" \
    grafana-upstream.rpm 2bf7008c1750ea9a1879e0214b73f107b0a0c1b21389b9640230eac84a6aba50

mkdir "$work/"{grafana,plugin,upstream,assets}
tar -xzf "$work/grafana-$version.tar.gz" --strip-components=1 -C "$work/grafana"
tar -xzf "$work/grafana-prometheus-datasource-$plugin_version.tar.gz" --strip-components=1 -C "$work/plugin"
export GOTOOLCHAIN=local GOPROXY=https://proxy.golang.org GOSUMDB=sum.golang.org
export GOMODCACHE="$work/go-mod-cache"
(cd "$work/grafana" && go work vendor)
(cd "$work/plugin" && GOWORK=off go mod vendor)
tar --sort=name --mtime="@$epoch" --owner=0 --group=0 --numeric-owner -C "$work" \
    -cf - grafana/vendor plugin/vendor | zstd -T8 -6 -o "$work/grafana-$version-go-vendor.tar.zst"

(
    cd "$work/upstream"
    rpm2cpio "$work/grafana-upstream.rpm" |
        cpio -idm --quiet './usr/share/grafana/public/*' './usr/share/grafana/data/plugins-bundled/prometheus/*'
)
upstream="$work/upstream/usr/share/grafana"
mkdir "$work/assets/plugins"
cp -a "$upstream/public" "$work/assets/"
cp -a "$upstream/data/plugins-bundled/prometheus" "$work/assets/plugins/"
# The distro rebuilds the plugin executable. Its checksums differ from upstream.
rm "$work/assets/plugins/prometheus/"{MANIFEST.txt,go_plugin_build_manifest,gpx_grafana-prometheus-datasource_linux_amd64}
python3 - "$work/assets" <<'PY'
import pathlib
import sys

for entry in pathlib.Path(sys.argv[1]).rglob('*'):
    if entry.is_symlink():
        raise SystemExit(f'Unexpected symbolic link: {entry}')
    if entry.is_file():
        with entry.open('rb') as stream:
            if stream.read(4) == b'\x7fELF':
                raise SystemExit(f'Unexpected ELF binary: {entry}')
PY
tar --sort=name --mtime="@$epoch" --owner=0 --group=0 --numeric-owner -C "$work/assets" \
    -cf - . | zstd -T8 -6 -o "$work/grafana-$version-web-assets.tar.zst"

sha256sum "$work/"*.tar.zst
