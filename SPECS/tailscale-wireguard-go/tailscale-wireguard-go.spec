# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           wireguard-go
%define go_import_path  github.com/tailscale/wireguard-go
%define commit_id 9e0ab45c16cafb2bed5dbb4cb911a4e1cec3c995

Name:           tailscale-wireguard-go
Version:        0+git20261106.9e0ab45
Release:        %autorelease
Summary:        Tailscale fork of the WireGuard userspace implementation
License:        MIT
URL:            https://github.com/tailscale/wireguard-go
#!RemoteAsset:  sha256:c70a356e65da7783e11337ed8d1e9d313f6712e183e2ea891841eeba77dc2890
Source0:        https://github.com/tailscale/wireguard-go/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

# https://github.com/WireGuard/wireguard-go/commit/e3c1354d27f53462801e1b86b4275699a6f9fdac
Patch1000:      1000-netstack-use-pointer-nil-check.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(gvisor.dev/gvisor)

%description
This package provides the Tailscale fork of the userspace WireGuard tunnel
implementation. Its command is named tailscale-wireguard-go to coexist with
the upstream wireguard-go command.

%package     -n go-github-tailscale-wireguard-go
Summary:        Go source for tailscale-wireguard-go
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}

Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/tools)
Requires:       go(gvisor.dev/gvisor)

%description -n go-github-tailscale-wireguard-go
This package contains the Tailscale-maintained Go implementation of the
WireGuard protocol, including tunnel, connection and device support.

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

%files -n go-github-tailscale-wireguard-go
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
