# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_commit 459199b62bd78c30a8bda6d826ca98a07b4cc25a
%global debug_package %{nil}

Name:           victoria-metrics-operator
Version:        0.76.0
Release:        %autorelease
Summary:        Kubernetes controller for VictoriaMetrics resources
License:        Apache-2.0 AND BSD-3-Clause AND ISC AND MIT AND MPL-2.0
URL:            https://github.com/VictoriaMetrics/operator
#!RemoteAsset:  sha256:6ceb34c65ed30244716ba2e104ee98bdd73d93965c39ad048db69f425d5ff1bd
Source0:        https://codeload.github.com/VictoriaMetrics/operator/tar.gz/%{upstream_commit}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:9362fcf82df73584aa6d97651090be324475345e8e48495eedf810557f00af84
Source1:        %{url}/releases/download/v%{version}/crd.yaml#/%{name}-%{version}-crds.yaml
# The upstream archive omits its vendor tree. See prepare-vendor.sh.
#!RemoteAsset:  sha256:473ad89552a92c5e22aaf574a1741418934a3b49eea95ab32505f9aad332eb25
Source2:        https://pickaxe.oerv.ac.cn/public/source/home:yufeng:victoria-metrics-operator-0.76/operator-build-inputs/%{name}-%{version}-vendor.tar.zst?rev=1#/%{name}-%{version}-vendor.tar.zst
Source3:        prepare-vendor.sh

BuildRequires:  go >= 1.27.4
BuildRequires:  go-rpm-macros
BuildRequires:  zstd
Requires:       %{name}-common = %{version}-%{release}
Requires:       ca-certificates

%description
VictoriaMetrics Operator reconciles VictoriaMetrics custom resources in
Kubernetes. This package contains the controller binary.

%package common
Summary:        Shared documentation and licenses for VictoriaMetrics Operator
BuildArch:      noarch

%description common
Documentation and bundled dependency licenses shared by VictoriaMetrics
Operator components.

%package config-reloader
Summary:        Configuration reloader for VictoriaMetrics components
Requires:       %{name}-common = %{version}-%{release}
Requires:       ca-certificates

%description config-reloader
The configuration reloader watches generated files and Kubernetes
Secrets. It notifies VictoriaMetrics workloads when configuration changes.

%package crds
Summary:        Custom resource definitions for VictoriaMetrics Operator
License:        Apache-2.0
BuildArch:      noarch

%description crds
The upstream Kubernetes custom resource definitions for this release of
VictoriaMetrics Operator. The package installs the schema manifest for
administrators to apply to their cluster.

%prep
%autosetup -n operator-%{upstream_commit}
tar --zstd -xf %{SOURCE2}

%build
export CGO_ENABLED=0 GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
export GOCACHE="$PWD/.go-cache" GOMODCACHE="$PWD/.go-mod-cache"
mkdir _bin
%{__go} build -mod=vendor -trimpath -buildvcs=false \
    -ldflags '-s -w -X github.com/VictoriaMetrics/VictoriaMetrics/lib/buildinfo.Version=operator-v%{version}' \
    -o _bin/victoria-metrics-operator ./cmd
%{__go} build -mod=vendor -trimpath -buildvcs=false \
    -ldflags '-s -w -X github.com/VictoriaMetrics/VictoriaMetrics/lib/buildinfo.Version=config-reloader-v%{version}' \
    -o _bin/victoria-metrics-config-reloader ./cmd/config-reloader

%install
install -d %{buildroot}%{_bindir}
install -pm0755 _bin/* %{buildroot}%{_bindir}/
install -Dpm0644 %{SOURCE1} %{buildroot}%{_datadir}/%{name}/crds.yaml
find vendor -type f \( -iname 'LICENSE*' -o -iname 'COPYING*' -o -iname 'NOTICE*' \) -print0 | \
    sort -z | while IFS= read -r -d '' notice; do
        printf '\n===== %%s =====\n' "$notice"
        cat "$notice"
    done > BUNDLED-LICENSES

%check
export CGO_ENABLED=0 GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
export GOCACHE="$PWD/.go-cache" GOMODCACHE="$PWD/.go-mod-cache"
_bin/victoria-metrics-operator -version
_bin/victoria-metrics-config-reloader -version
%{__go} test -mod=vendor -short ./internal/config
for kind in VMCluster VMAgent VMRule VMPodScrape VMServiceScrape; do
    grep -q "kind: $kind$" %{buildroot}%{_datadir}/%{name}/crds.yaml
done

%files
%{_bindir}/victoria-metrics-operator

%files common
%license LICENSE BUNDLED-LICENSES
%doc README.md

%files config-reloader
%{_bindir}/victoria-metrics-config-reloader

%files crds
%license LICENSE
%{_datadir}/%{name}/

%changelog
%autochangelog
