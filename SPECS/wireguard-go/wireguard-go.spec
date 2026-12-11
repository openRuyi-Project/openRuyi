# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           wireguard
%define go_import_path  golang.zx2c4.com/wireguard
%define commit_id       ecfc5a8d54462e18e13c72173e2623d16d8e25a0

Name:           wireguard-go
Version:        0+git20260522.ecfc5a8
Release:        %autorelease
Summary:        WireGuard userspace tunnel implementation
License:        MIT
URL:            https://github.com/WireGuard/wireguard-go
#!RemoteAsset:  sha256:919aabd92bedd7081106f2ef84b89ce6cbae9ce2799fc19373c7ea25be490237
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(gvisor.dev/gvisor)

%description
This package provides the userspace WireGuard tunnel implementation.

%package     -n go-golang.zx2c4-wireguard
Summary:        Go source for wireguard-go
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}

Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sys)
Requires:       go(gvisor.dev/gvisor)

%description -n go-golang.zx2c4-wireguard
This package contains Go implementations of WireGuard devices, tunnels
and connection handling.

%build
%go_common
export GOTOOLCHAIN=local
install -d %{_builddir}/program-bin
go build -v -buildmode=pie -trimpath -o %{_builddir}/program-bin/%{name} %{go_import_path}

%install
install -Dpm0755 %{_builddir}/program-bin/%{name} %{buildroot}%{_bindir}/%{name}
%buildsystem_golangmodules_install

%check -p
%{buildroot}%{_bindir}/%{name} --version

%files
%doc README.md
%license LICENSE
%{_bindir}/%{name}

%files -n go-golang.zx2c4-wireguard
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
