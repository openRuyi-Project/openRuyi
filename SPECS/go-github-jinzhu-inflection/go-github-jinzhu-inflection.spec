# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           inflection
%define go_import_path  github.com/jinzhu/inflection

Name:           go-github-jinzhu-inflection
Version:        1.0.0
Release:        %autorelease
Summary:        Go library for github.com/jinzhu/inflection
License:        MIT
URL:            https://github.com/jinzhu/inflection
#!RemoteAsset:  sha256:582808364cc268544e3e6775b15d7fffbc28ccfb930a29840bb25e32d7d95e1f
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/jinzhu/inflection.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
