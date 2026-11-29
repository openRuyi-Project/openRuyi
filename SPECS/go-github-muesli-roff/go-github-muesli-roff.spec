# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           roff
%define go_import_path  github.com/muesli/roff

Name:           go-github-muesli-roff
Version:        0.1.0
Release:        %autorelease
Summary:        Write roff manual page documents in Go
License:        MIT
URL:            https://github.com/muesli/roff
#!RemoteAsset:  sha256:cfc5290374b43e2a3197f39701ec6fee32b79a67f47c5102c7430eba88a9826c
Source0:        https://github.com/muesli/roff/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# TestTitleHeading asserts time.Now() equals hardcoded "2022-01-11".
BuildOption(check):  -skip '^TestTitleHeading$'

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/muesli/roff) = %{version}

%description
roff is a Go library for programmatically generating roff-formatted manual pages.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
