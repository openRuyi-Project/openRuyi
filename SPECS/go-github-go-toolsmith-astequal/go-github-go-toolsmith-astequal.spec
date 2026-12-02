# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           astequal
%define go_import_path  github.com/go-toolsmith/astequal

Name:           go-github-go-toolsmith-astequal
Version:        1.2.0
Release:        %autorelease
Summary:        Equality and differences for Go AST nodes
License:        MIT
URL:            https://github.com/go-toolsmith/astequal
#!RemoteAsset:  sha256:c728110b9472e912aa1006bb3213fdf1feb0a856d90d35a02587c8d8e001312c
Source0:        https://github.com/go-toolsmith/astequal/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
# Test-only bootstrap avoids the strparse/astequal example-test cycle.
#!RemoteAsset:  sha256:822c63bb396f5a0d75a5a24136355593cc4d72afe71f019b4128577598e62680
Source1:        https://github.com/go-toolsmith/strparse/archive/v1.1.0.tar.gz#/strparse-1.1.0.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/google/go-cmp)

%description
Astequal compares Go abstract syntax trees and reports structural
differences while ignoring source positions.

%prep -a
# Use the real parser in tests; no bootstrap dependency is installed.
mkdir -p %{_builddir}/go/src/github.com/go-toolsmith/strparse
tar -xf %{SOURCE1} --strip-components=1 -C %{_builddir}/go/src/github.com/go-toolsmith/strparse

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
