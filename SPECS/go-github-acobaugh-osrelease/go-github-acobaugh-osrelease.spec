# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           osrelease
%define go_import_path  github.com/acobaugh/osrelease

Name:           go-github-acobaugh-osrelease
Version:        0.1.0
Release:        %autorelease
Summary:        Go library for github.com/acobaugh/osrelease
License:        BSD-3-Clause
URL:            https://github.com/acobaugh/osrelease
#!RemoteAsset:  sha256:25c6658a01434cba0abf72dc24775dcdafb9fdb45c47625fb35ffebc76135b93
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/acobaugh/osrelease.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
