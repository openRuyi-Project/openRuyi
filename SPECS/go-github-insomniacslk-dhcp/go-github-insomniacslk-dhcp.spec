# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           dhcp
%define go_import_path  github.com/insomniacslk/dhcp
%define commit_id 234b97448faee419f5a65d82cf305f1bfa627895

Name:           go-github-insomniacslk-dhcp
Version:        0+git20260901.234b974
Release:        %autorelease
Summary:        DHCPv4 and DHCPv6 libraries for Go
License:        BSD-3-Clause
URL:            https://github.com/insomniacslk/dhcp
#!RemoteAsset:  sha256:a5cf3dab62a12df5711fa9b7eaa79c36a86cb86144dbc855023be4f41da2063b
Source0:        https://github.com/insomniacslk/dhcp/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/hugelgupf/socketpair)
BuildRequires:  go(github.com/jsimonetti/rtnetlink)
BuildRequires:  go(github.com/mdlayher/netlink)
BuildRequires:  go(github.com/mdlayher/packet)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/u-root/uio)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/jsimonetti/rtnetlink)
Requires:       go(github.com/mdlayher/netlink)
Requires:       go(github.com/mdlayher/packet)
Requires:       go(github.com/u-root/uio)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sys)

%description
This package provides DHCPv4 and DHCPv6 packet handling, clients, servers
and network boot helpers.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
