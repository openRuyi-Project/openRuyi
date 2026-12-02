# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           astcopy
%define go_import_path  github.com/go-toolsmith/astcopy

Name:           go-github-go-toolsmith-astcopy
Version:        1.1.0
Release:        %autorelease
Summary:        Deep copy operations for Go AST nodes
License:        MIT
URL:            https://github.com/go-toolsmith/astcopy
#!RemoteAsset:  sha256:44489b1449a949c29fac89ff9e0ce8ac5f8424fc2e190e3bcb131fef075c72c3
Source0:        https://github.com/go-toolsmith/astcopy/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/go-toolsmith/astequal)
BuildRequires:  go(github.com/go-toolsmith/strparse)
BuildRequires:  go(golang.org/x/exp/typeparams)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(golang.org/x/exp/typeparams)

%description
Astcopy implements deep copies of Go abstract syntax trees without
reflection.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
