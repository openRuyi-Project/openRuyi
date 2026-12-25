# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global prometheus_plugin_version 13.3.2
%global upstream_commit 4382f47d9e675888cc1d547a3c6dd559b255a358
%global build_epoch 1796743754
%global offline_assets https://pickaxe.oerv.ac.cn/public/source/home:yufeng:grafana-13.4/grafana-build-inputs
%global debug_package %{nil}

Name:           grafana
Version:        13.4.0
Release:        %autorelease
Summary:        Web application for querying and visualizing observability data
License:        AGPL-3.0-only AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND ISC AND MIT AND MPL-2.0 AND OFL-1.1 AND Unicode-DFS-2016
URL:            https://github.com/grafana/grafana
#!RemoteAsset:  sha256:b1e8b23b2e5cfdc5979d122f305951803ae600c648f084f6d212461abe5d2b51
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:dd423923f7b1ea63f24dd02742cd3d459a9b255b6bdb1b6d5085d141aef96476
Source1:        https://github.com/grafana/grafana-prometheus-datasource/archive/refs/tags/v%{prometheus_plugin_version}.tar.gz#/grafana-prometheus-datasource-%{prometheus_plugin_version}.tar.gz
# See prepare-build-inputs.sh for the pinned upstream input and generation commands.
#!RemoteAsset:  sha256:78a445868ed7ebf8e6b9c4fb1d0fcd9e8e6b13a809356b3e3db88a57f32e5c3a
Source2:        %{offline_assets}/grafana-%{version}-go-vendor.tar.zst?rev=1#/grafana-%{version}-go-vendor.tar.zst
#!RemoteAsset:  sha256:059d1131196c1db28858afc77cc9f52a9e4768d70a967d22a817eb0748db60fd
Source3:        %{offline_assets}/grafana-%{version}-web-assets.tar.zst?rev=1#/grafana-%{version}-web-assets.tar.zst
Source4:        grafana.ini
Source5:        grafana.service
Source6:        grafana.sysusers
Source7:        prepare-build-inputs.sh

BuildRequires:  go >= 1.27.4
BuildRequires:  go-rpm-macros
BuildRequires:  systemd-rpm-macros
BuildRequires:  util-linux
BuildRequires:  zstd

Requires:       ca-certificates
%{?systemd_requires}

%description
Grafana provides dashboards and alerting for metrics and other
observability data. This package includes the Grafana OSS server,
web interface, and a native Prometheus data source.

%prep
%autosetup -n %{name}-%{version}
mkdir prometheus-datasource offline-inputs web-assets
tar -xzf %{SOURCE1} --strip-components=1 -C prometheus-datasource
tar --zstd -xf %{SOURCE2} -C offline-inputs
tar --zstd -xf %{SOURCE3} -C web-assets
mv offline-inputs/grafana/vendor vendor
mv offline-inputs/plugin/vendor prometheus-datasource/vendor

%build
export GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off CGO_ENABLED=0
export GOCACHE="$PWD/.go-cache" GOMODCACHE="$PWD/.go-mod-cache"
export GOMAXPROCS=4
mkdir bin
%{__go} build -mod=vendor -trimpath -buildvcs=false -tags oss \
    -ldflags '-s -w -X main.version=%{version} -X main.commit=%{upstream_commit} -X main.buildBranch=v%{version} -X main.buildstamp=%{build_epoch}' \
    -o bin/grafana ./pkg/cmd/grafana
(
    cd prometheus-datasource
    export GOWORK=off
    %{__go} build -mod=vendor -trimpath -buildvcs=false -ldflags '-s -w' \
        -o "../bin/gpx_grafana-prometheus-datasource_linux_$(%{__go} env GOARCH)" ./pkg
)

%install
install -Dpm0755 bin/grafana %{buildroot}%{_bindir}/grafana
grafana_share=%{buildroot}%{_datadir}/grafana
grafana_plugins=%{buildroot}%{_libexecdir}/grafana/plugins
install -d "$grafana_share" "$grafana_plugins" %{buildroot}%{_sysconfdir}/grafana/provisioning
cp -a web-assets/public conf "$grafana_share/"
# Grafana requires all files of a plugin to resolve inside its own directory.
cp -a web-assets/plugins/prometheus "$grafana_plugins/"
plugin_binary="gpx_grafana-prometheus-datasource_linux_$(%{__go} env GOARCH)"
install -pm0755 "bin/$plugin_binary" "$grafana_plugins/prometheus/$plugin_binary"
# Preserve the paths used by the web bundles while storing identical assets once.
find "$grafana_share/public" -type f -name CHANGELOG.md -empty -delete
hardlink --quiet --minimum-size 3 --ignore-time --reflink=never "$grafana_share/public"
install -Dpm0644 %{SOURCE4} %{buildroot}%{_sysconfdir}/grafana/grafana.ini
install -Dpm0644 %{SOURCE5} %{buildroot}%{_unitdir}/grafana.service
install -Dpm0644 %{SOURCE6} %{buildroot}%{_sysusersdir}/grafana.conf
cp prometheus-datasource/LICENSE LICENSE.prometheus-datasource
find vendor prometheus-datasource/vendor -type f \
    \( -iname 'LICENSE*' -o -iname 'COPYING*' -o -iname 'NOTICE*' \) -print0 | \
    sort -z | while IFS= read -r -d '' notice; do
        printf '\n===== %%s =====\n' "$notice"
        cat "$notice"
    done > BUNDLED-LICENSES

%check
export GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off CGO_ENABLED=0
export GOCACHE="$PWD/.go-cache" GOMODCACHE="$PWD/.go-mod-cache"
export GOMAXPROCS=4
bin/grafana --version
test -s web-assets/public/build/assets-manifest.json
test -s web-assets/plugins/prometheus/module.js
%{__go} test -mod=vendor ./pkg/util/sqlite

%pre
%sysusers_create_package %{name} %{SOURCE6}

%post
%systemd_post grafana.service

%preun
%systemd_preun grafana.service

%postun
%systemd_postun_with_restart grafana.service

%files
%license LICENSE LICENSE.prometheus-datasource NOTICE.md BUNDLED-LICENSES
%doc README.md
%{_bindir}/grafana
%{_libexecdir}/grafana/
%{_datadir}/grafana/
%dir %{_sysconfdir}/grafana
%dir %{_sysconfdir}/grafana/provisioning
%config(noreplace) %{_sysconfdir}/grafana/grafana.ini
%{_unitdir}/grafana.service
%{_sysusersdir}/grafana.conf

%changelog
%autochangelog
