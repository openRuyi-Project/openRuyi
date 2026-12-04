# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gettext-go
%define go_import_path  github.com/chai2010/gettext-go

Name:           go-github-chai2010-gettext-go
Version:        1.0.3
Release:        %autorelease
Summary:        GNU gettext-compatible translation libraries for Go
License:        BSD-3-Clause
URL:            https://github.com/chai2010/gettext-go
#!RemoteAsset:  sha256:e57fb1c061e62e532ec7740eebeabc99676ff87e165206be2d548fb61e4972fd
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/chai2010/gettext-go) = %{version}

%description
This library loads gettext translation catalogs and provides message
lookup, plural handling and PO/MO encoding for Go applications.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
