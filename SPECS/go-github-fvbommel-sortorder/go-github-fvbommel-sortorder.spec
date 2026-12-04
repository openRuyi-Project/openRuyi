# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           sortorder
%define go_import_path  github.com/fvbommel/sortorder

Name:           go-github-fvbommel-sortorder
Version:        1.1.0
Release:        %autorelease
Summary:        Natural-order string sorting functions for Go
License:        MIT
URL:            https://github.com/fvbommel/sortorder
#!RemoteAsset:  sha256:30b2f0aa4e0e7bdc61f3980f0faa701ab1a8db8a7500edf73aab1c4112ebfcb3
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/fvbommel/sortorder) = %{version}

%description
Package sortorder implements sort.Interface variants and comparison helpers for
natural human string sorting (comparing embedded digit sequences numerically).

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
