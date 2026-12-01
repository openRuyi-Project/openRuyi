# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: wangyf0611 <wangyufeng@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           containerd
%define go_import_path  github.com/containerd/containerd/v2
%define api_import_path github.com/containerd/containerd/api
%define main_version    2.4.2
%define api_version     1.12.0
%global commit          b7a25261e029d68978bbf290df0a62fc819b3c51

Name:           containerd
Version:        %{main_version}
Release:        %autorelease
Summary:        Industry-standard container runtime
License:        Apache-2.0
URL:            https://containerd.io
VCS:            git:https://github.com/containerd/containerd.git
#!RemoteAsset:  sha256:02cbbecd0ef78a521d124afa791b843ba5458ef206e1f7f017999ff45c80c0b4
Source0:        https://github.com/containerd/containerd/archive/refs/tags/v%{main_version}.tar.gz#/%{name}-%{main_version}.tar.gz

BuildRequires:  go >= 1.26.3
BuildRequires:  go-rpm-macros
BuildRequires:  make
BuildRequires:  systemd-rpm-macros

Requires:       runc
%{?systemd_requires}

%description
containerd is an industry-standard container runtime with an emphasis on
simplicity, robustness, and portability. It manages the complete container
lifecycle of its host system, including image transfer and storage, container
execution and supervision, low-level storage, and network attachments.
The CRI plugin is included for Kubernetes integration.

%package     -n go-github-containerd-containerd-api
Version:        %{api_version}
Summary:        containerd gRPC and protobuf API Go source
BuildArch:      noarch
Provides:       go(%{api_import_path}) = %{api_version}
Requires:       go(github.com/containerd/ttrpc)
Requires:       go(github.com/containerd/typeurl/v2)
Requires:       go(github.com/opencontainers/image-spec)
Requires:       go(google.golang.org/genproto/googleapis/rpc)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)

%description -n go-github-containerd-containerd-api
This package provides the reusable Go source tree for github.com/containerd/containerd/api.

%package     -n go-github-containerd-containerd-v2
Version:        %{main_version}
Summary:        Go source library for containerd v2
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{main_version}
Requires:       go(%{api_import_path}) = %{api_version}
Requires:       go(dario.cat/mergo)
Requires:       go(github.com/Microsoft/go-winio)
Requires:       go(github.com/Microsoft/hcsshim)
Requires:       go(github.com/containerd/cgroups/v3)
Requires:       go(github.com/containerd/console)
Requires:       go(github.com/containerd/continuity)
Requires:       go(github.com/containerd/errdefs)
Requires:       go(github.com/containerd/errdefs/pkg)
Requires:       go(github.com/containerd/fifo)
Requires:       go(github.com/containerd/log)
Requires:       go(github.com/containerd/log/otel)
Requires:       go(github.com/containerd/platforms)
Requires:       go(github.com/containerd/plugin)
Requires:       go(github.com/containerd/ttrpc)
Requires:       go(github.com/containerd/typeurl/v2)
Requires:       go(github.com/distribution/reference)
Requires:       go(github.com/docker/go-units)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/moby/locker)
Requires:       go(github.com/moby/sys/mountinfo)
Requires:       go(github.com/moby/sys/sequential)
Requires:       go(github.com/moby/sys/signal)
Requires:       go(github.com/moby/sys/user)
Requires:       go(github.com/moby/sys/userns)
Requires:       go(github.com/opencontainers/go-digest)
Requires:       go(github.com/opencontainers/image-spec)
Requires:       go(github.com/opencontainers/runtime-spec)
Requires:       go(github.com/pkg/errors)
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(go.etcd.io/bbolt)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)

%description -n go-github-containerd-containerd-v2
This package provides the reusable Go source tree for github.com/containerd/containerd/v2
used by container tooling and image inspection libraries.

%prep
%autosetup -n %{name}-%{main_version}

%build
export GO111MODULE=on
export GOFLAGS="-mod=vendor -trimpath -modcacherw"
export GOCACHE=%{_builddir}/go-build-cache
export CGO_ENABLED=0
%make_build VERSION=v%{main_version} REVISION=%{commit} \
    STATIC=1 GO_BUILD_FLAGS="-trimpath" \
    COMMANDS="ctr containerd containerd-shim-runc-v2" binaries

%install
install -Dpm0755 bin/containerd %{buildroot}%{_bindir}/containerd
install -Dpm0755 bin/containerd-shim-runc-v2 \
    %{buildroot}%{_bindir}/containerd-shim-runc-v2
install -Dpm0755 bin/ctr %{buildroot}%{_bindir}/ctr

install -Dpm0644 containerd.service %{buildroot}%{_unitdir}/containerd.service
sed -i 's#/usr/local/bin/containerd#%{_bindir}/containerd#' \
    %{buildroot}%{_unitdir}/containerd.service

install -d %{buildroot}%{_sysconfdir}/containerd
bin/containerd config default > %{buildroot}%{_sysconfdir}/containerd/config.toml

# Install clean noarch Go source subpackages (api and v2 root without vendor or compiled bins).
install -d %{buildroot}%{go_sys_gopath}/github.com/containerd/containerd
cp -a api %{buildroot}%{go_sys_gopath}/github.com/containerd/containerd/api
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}
find . -maxdepth 1 -mindepth 1 -not -name api -not -name bin -not -name vendor \
    -not -name '.git*' -exec cp -a {} %{buildroot}%{go_sys_gopath}/%{go_import_path}/ \;

%check
export GOTOOLCHAIN=local
export GOCACHE=%{_builddir}/go-build-cache
CGO_ENABLED=0 go test -mod=vendor ./core/images/...
%{buildroot}%{_bindir}/containerd --version
%{buildroot}%{_bindir}/ctr --version
%{buildroot}%{_bindir}/containerd-shim-runc-v2 --help >/dev/null
grep -q 'io.containerd.grpc.v1.cri' \
    %{buildroot}%{_sysconfdir}/containerd/config.toml

%post
%systemd_post containerd.service

%preun
%systemd_preun containerd.service

%postun
%systemd_postun_with_restart containerd.service

%files
%doc README.md RELEASES.md docs/
%license LICENSE NOTICE vendor/modules.txt
%{_bindir}/containerd
%{_bindir}/containerd-shim-runc-v2
%{_bindir}/ctr
%dir %{_sysconfdir}/containerd
%config(noreplace) %{_sysconfdir}/containerd/config.toml
%{_unitdir}/containerd.service

%files -n go-github-containerd-containerd-api
%license LICENSE NOTICE
%{go_sys_gopath}/%{api_import_path}

%files -n go-github-containerd-containerd-v2
%doc README.md
%license LICENSE NOTICE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
