# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           liner
%define go_import_path  github.com/peterh/liner

Name:           go-github-peterh-liner
Version:        1.2.2
Release:        %autorelease
Summary:        Command-line editing and history library for Go
License:        MIT
URL:            https://github.com/peterh/liner
#!RemoteAsset:  sha256:3c14c4eea1be82f4182bf7b0c6f064847333f3afbcfb8b8c1d1c0bb8b7ed65d9
Source0:        https://github.com/peterh/liner/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/mattn/go-runewidth)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(github.com/peterh/liner) = %{version}

Requires:       go(github.com/mattn/go-runewidth)
Requires:       go(golang.org/x/sys)

%description
Liner provides command-line editing, history and completion for Go
applications on Unix-like systems and Windows.

%files
%doc README.md
%license COPYING
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
