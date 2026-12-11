# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           packet
%define go_import_path  github.com/mdlayher/packet

Name:           go-github-mdlayher-packet
Version:        1.1.2
Release:        %autorelease
Summary:        Linux packet sockets for Go
License:        MIT
URL:            https://github.com/mdlayher/packet
#!RemoteAsset:  sha256:e9835cf7be2840c5c1a6284d253cc0952b65b7fca8b3253328cccdf8f3fa7dbc
Source0:        https://github.com/mdlayher/packet/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/josharian/native)
BuildRequires:  go(github.com/mdlayher/socket)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/josharian/native)
Requires:       go(github.com/mdlayher/socket)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sys)

%description
Packet provides access to Linux AF_PACKET sockets for reading and
writing network frames.

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
