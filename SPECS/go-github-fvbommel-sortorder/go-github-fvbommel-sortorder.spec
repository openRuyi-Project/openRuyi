# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           sortorder
%define go_import_path  github.com/fvbommel/sortorder

Name:           go-github-fvbommel-sortorder
Version:        1.2.0
Release:        %autorelease
Summary:        Implements sort orders and comparison functions
License:        MIT
URL:            https://github.com/fvbommel/sortorder
#!RemoteAsset:  sha256:0dc9a2e9adb9b981f2b7933f4b8179ce14db2e82ccc31525d634a4a879eafb1c
Source0:        https://github.com/fvbommel/sortorder/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/fvbommel/sortorder) = %{version}

%description
Go utilities for natural sorting and ordering comparisons.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
