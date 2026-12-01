# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           netipx
%define go_import_path  go4.org/netipx
%define commit_id 3075585bcbeb7a9f042662e543b03efe900018be

Name:           go-go4-netipx
Version:        0+git20260823.3075585
Release:        %autorelease
Summary:        Additional IP address operations for Go
License:        BSD-3-Clause
URL:            https://github.com/go4org/netipx
#!RemoteAsset:  sha256:434d1897ca960318f5b7a8ba3322a3ed8865deeec45dff58aabbecc73e3cba97
Source0:        https://github.com/go4org/netipx/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Netipx extends net/netip with IP address sets, ranges and prefix utilities.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
