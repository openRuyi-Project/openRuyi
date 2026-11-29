# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-gitignore
%define go_import_path  github.com/sabhiram/go-gitignore

Name:           go-github-sabhiram-go-gitignore
Version:        1.0.2
Release:        %autorelease
Summary:        Gitignore pattern matching library for Go
License:        MIT
URL:            https://github.com/sabhiram/go-gitignore
#!RemoteAsset:  sha256:bef1c78c8bc4591d53f867e80b39dbe43cb208a31bd3c27fbcf67206936325c8
Source0:        https://github.com/sabhiram/go-gitignore/archive/%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(github.com/sabhiram/go-gitignore) = %{version}

%description
go-gitignore parses gitignore rules and matches file paths against ignore patterns
in Go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
