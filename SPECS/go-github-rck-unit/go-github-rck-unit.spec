# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           unit
%define go_import_path  github.com/rck/unit

Name:           go-github-rck-unit
Version:        0.0.3
Release:        %autorelease
Summary:        Storage size units for Go
License:        BSD-3-Clause
URL:            https://github.com/rck/unit
#!RemoteAsset:  sha256:c53a4ae457a5a46a6702e75720fcbec84812ac02dd3ec5eaa9512a7ba3e2c17b
Source0:        %{url}/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Unit parses and formats quantities using decimal and binary size units.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
