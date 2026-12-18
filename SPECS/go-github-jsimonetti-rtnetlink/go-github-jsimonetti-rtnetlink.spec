# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           rtnetlink
%define go_import_path  github.com/jsimonetti/rtnetlink

Name:           go-github-jsimonetti-rtnetlink
Version:        1.4.2
Release:        %autorelease
Summary:        Linux routing netlink interface for Go
License:        MIT
URL:            https://github.com/jsimonetti/rtnetlink
#!RemoteAsset:  sha256:6753cf38b97588fae472fb1ff04f48430136323825c584b296c3a7535642532a
Source0:        https://github.com/jsimonetti/rtnetlink/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/mdlayher/netlink)
BuildRequires:  go(golang.org/x/sys/unix)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/mdlayher/netlink)
Requires:       go(golang.org/x/sys/unix)

%description
Rtnetlink provides access to Linux links, addresses, routes and neighbor
entries through the routing netlink protocol.

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
