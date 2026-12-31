# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global core_commit    6d5ff24883ed5786c22948bc4fd2b5826c0de3c6
%global cluster_commit 508475fa59e5cba3439396bdf485c520ee0dc2bf
%global debug_package  %{nil}

Name:           victoria-metrics
Version:        1.158.0
Release:        %autorelease
Summary:        Time series database for monitoring metrics
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://victoriametrics.com/
VCS:            git:https://github.com/VictoriaMetrics/VictoriaMetrics.git
#!RemoteAsset:  sha256:a3e77760ca42dad2b472ca40063bbcb8a1370092f475101ccc983ceff84d2612
Source0:        https://codeload.github.com/VictoriaMetrics/VictoriaMetrics/tar.gz/%{core_commit}#/VictoriaMetrics-%{version}.tar.gz
#!RemoteAsset:  sha256:c2dec6696f6ee3537af51f651be22cdce29ed428789ec623bf337cab53561188
Source1:        https://codeload.github.com/VictoriaMetrics/VictoriaMetrics/tar.gz/%{cluster_commit}#/VictoriaMetrics-%{version}-cluster.tar.gz
Source2:        victoria-metrics.service
Source3:        victoria-metrics.sysusers
Source4:        vmui-notices.txt
Source5:        prepare-vmui-notices.py

BuildRequires:  go >= 1.27.4
BuildRequires:  go-rpm-macros
BuildRequires:  systemd-rpm-macros

Requires:       %{name}-common = %{version}-%{release}
Requires:       ca-certificates
%{?systemd_requires}

%description
VictoriaMetrics is a time series database with a Prometheus-compatible
HTTP API. This package contains the single-node server and its systemd
unit.

%package        common
Summary:        Shared documentation and licenses for VictoriaMetrics
BuildArch:      noarch

%description    common
Documentation and bundled dependency licenses shared by VictoriaMetrics.

%package        vmagent
Summary:        Metrics collection and remote write agent
Requires:       %{name}-common = %{version}-%{release}
Requires:       ca-certificates

%description    vmagent
vmagent scrapes metrics and forwards samples to a Prometheus remote write
endpoint, with buffering during temporary delivery failures.

%package        cluster
Summary:        VictoriaMetrics cluster components
Requires:       %{name}-common = %{version}-%{release}
Requires:       ca-certificates

%description    cluster
The VictoriaMetrics cluster edition contains vminsert for ingestion,
vmstorage for persistence, and vmselect for queries.

%prep
%autosetup -n VictoriaMetrics-%{core_commit}
mkdir cluster
tar -xzf %{SOURCE1} --strip-components=1 -C cluster

%build
export CGO_ENABLED=0 GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
export GOCACHE="$PWD/.go-cache" GOMODCACHE="$PWD/.go-mod-cache"
binary_dir="$PWD/_bin"
mkdir "$binary_dir"
for component in victoria-metrics vmagent; do
    %{__go} build -mod=vendor -trimpath -buildvcs=false \
        -ldflags "-s -w -X github.com/VictoriaMetrics/VictoriaMetrics/lib/buildinfo.Version=$component-v%{version}" \
        -o "$binary_dir/$component" "./app/$component"
done
(
    cd cluster
    for component in vminsert vmstorage vmselect; do
        %{__go} build -mod=vendor -trimpath -buildvcs=false \
            -ldflags "-s -w -X github.com/VictoriaMetrics/VictoriaMetrics/lib/buildinfo.Version=$component-v%{version}-cluster" \
            -o "$binary_dir/$component" "./app/$component"
    done
)

%install
install -d %{buildroot}%{_bindir}
install -pm0755 _bin/{victoria-metrics,vmagent,vminsert,vmstorage,vmselect} %{buildroot}%{_bindir}/
install -Dpm0644 %{SOURCE2} %{buildroot}%{_unitdir}/victoria-metrics.service
install -Dpm0644 %{SOURCE3} %{buildroot}%{_sysusersdir}/victoria-metrics.conf
find vendor cluster/vendor -type f \
    \( -iname 'LICENSE*' -o -iname 'COPYING*' -o -iname 'NOTICE*' \) -print0 | \
    sort -z | while IFS= read -r -d '' notice; do
        printf '\n===== %%s =====\n' "$notice"
        cat "$notice"
    done > BUNDLED-LICENSES
cp -p %{SOURCE4} VMUI-NOTICES

%check
export CGO_ENABLED=0 GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
export GOCACHE="$PWD/.go-cache" GOMODCACHE="$PWD/.go-mod-cache"
for binary in _bin/*; do
    "$binary" -version
done
%{__go} test -mod=vendor -short ./lib/encoding ./lib/promrelabel
(cd cluster && %{__go} test -mod=vendor -short ./lib/encoding)
test -s cluster/app/vmselect/vmui/index.html

%pre
%sysusers_create_package %{name} %{SOURCE3}

%post
%systemd_post victoria-metrics.service

%preun
%systemd_preun victoria-metrics.service

%postun
%systemd_postun_with_restart victoria-metrics.service

%files
%{_bindir}/victoria-metrics
%{_unitdir}/victoria-metrics.service
%{_sysusersdir}/victoria-metrics.conf

%files common
%doc README.md
%license LICENSE BUNDLED-LICENSES VMUI-NOTICES

%files vmagent
%{_bindir}/vmagent

%files cluster
%{_bindir}/vminsert
%{_bindir}/vmselect
%{_bindir}/vmstorage

%changelog
%autochangelog
