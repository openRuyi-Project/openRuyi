# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gval
%define go_import_path  github.com/Intevation/gval

Name:           go-github-intevation-gval
Version:        1.3.0
Release:        %autorelease
Summary:        Go library for github.com/Intevation/gval
License:        BSD-3-Clause
URL:            https://github.com/Intevation/gval
#!RemoteAsset:  sha256:e2495d9ab783092210017152cf6e0f539395aae95f7efcba11e034cfaf425897
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/shopspring/decimal)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/shopspring/decimal)

%description
This package provides the Go library source for github.com/Intevation/gval.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
