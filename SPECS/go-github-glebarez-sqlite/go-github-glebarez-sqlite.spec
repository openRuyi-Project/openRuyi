# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           sqlite
%define go_import_path  github.com/glebarez/sqlite

Name:           go-github-glebarez-sqlite
Version:        1.11.0
Release:        %autorelease
Summary:        Go library for github.com/glebarez/sqlite
License:        MIT
URL:            https://github.com/glebarez/sqlite
#!RemoteAsset:  sha256:a0f21eebe04ccf26f89e0dcc271113c69f435543f713005112286a7d856fcd05
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/glebarez/go-sqlite)
BuildRequires:  go(gorm.io/gorm)
BuildRequires:  go(modernc.org/sqlite)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/glebarez/go-sqlite)
Requires:       go(gorm.io/gorm)
Requires:       go(modernc.org/sqlite)

%description
This package provides the Go library source for github.com/glebarez/sqlite.

%files
%doc README.md
%license License
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
