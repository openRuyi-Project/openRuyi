# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           netlink
%define go_import_path  github.com/tailscale/netlink
%define commit_id       4d49adab4de7834ae4f947a77d873d89ff476bc7

Name:           go-github-tailscale-netlink
Version:        0+git20240822.4d49ada
Release:        %autorelease
Summary:        Tailscale fork of the Linux netlink library
License:        Apache-2.0
URL:            https://github.com/tailscale/netlink
#!RemoteAsset:  sha256:08354068e2a1fafab1285821baa824c053af076aff889e5aa4388db0dcbfbc58
Source0:        https://github.com/tailscale/netlink/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/vishvananda/netns)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/vishvananda/netns)
Requires:       go(golang.org/x/sys)

%description
This package exposes Linux network configuration through netlink,
including interfaces, addresses, routes and traffic control.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
