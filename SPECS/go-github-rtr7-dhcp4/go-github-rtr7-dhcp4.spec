# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           dhcp4
%define go_import_path  github.com/rtr7/dhcp4
%define commit_id       18c84d089b4648dc5ea2ffe30efa65dfcb8a31ca

Name:           go-github-rtr7-dhcp4
Version:        0+git20261202.18c84d089b46
Release:        %autorelease
Summary:        Construct DHCPv4 clients in Go
License:        Apache-2.0
URL:            https://github.com/rtr7/dhcp4
#!RemoteAsset:  sha256:0a48be5e91ce4cc10f8d73ea35488314025c269d2d10431858b2bb6a450e50fe
Source0:        https://github.com/rtr7/dhcp4/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/gopacket)
BuildRequires:  go(github.com/mdlayher/packet)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/google/gopacket)
Requires:       go(github.com/mdlayher/packet)

%description
This package provides DHCPv4 packet construction and client helpers.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
