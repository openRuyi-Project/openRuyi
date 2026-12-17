#!/usr/bin/env bash
# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-License-Identifier: MulanPSL-2.0

set -euo pipefail

output_dir=$(realpath "${1:?Supply an existing output directory}")
version=0.76.0
commit=459199b62bd78c30a8bda6d826ca98a07b4cc25a
source_sha=6ceb34c65ed30244716ba2e104ee98bdd73d93965c39ad048db69f425d5ff1bd
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export LC_ALL=C GOTOOLCHAIN=local GOPROXY=https://proxy.golang.org,direct
export GOSUMDB=sum.golang.org GOMODCACHE="$work/modcache"
test "$(go env GOVERSION)" = go1.27.4
curl --fail --location --silent --show-error \
    "https://codeload.github.com/VictoriaMetrics/operator/tar.gz/$commit" -o "$work/source.tar.gz"
printf '%s  %s\n' "$source_sha" "$work/source.tar.gz" | sha256sum --check
mkdir "$work/source"
tar -xzf "$work/source.tar.gz" --strip-components=1 -C "$work/source"
cd "$work/source"
go mod vendor
archive="$output_dir/victoria-metrics-operator-$version-vendor.tar.zst"
tar --sort=name --mtime=@1795795222 --owner=0 --group=0 --numeric-owner -cf - vendor | \
    zstd -6 -T4 -o "$archive"
sha256sum "$archive"
