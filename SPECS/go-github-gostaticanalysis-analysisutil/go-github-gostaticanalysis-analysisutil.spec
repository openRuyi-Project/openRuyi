# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           analysisutil
%define go_import_path  github.com/gostaticanalysis/analysisutil

Name:           go-github-gostaticanalysis-analysisutil
Version:        0.7.1
Release:        %autorelease
Summary:        Utilities for Go static analysis
License:        MIT
URL:            https://github.com/gostaticanalysis/analysisutil
#!RemoteAsset:  sha256:97675d7bd0df22e1b58e48cf6cce3f70ebff10c0f177b02ed2e62c0dc6a571cf
Source0:        https://github.com/gostaticanalysis/analysisutil/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Retain all tests with the current x/tools API and analyzer validation.
Patch2000:      2000-update-test-harness-for-current-tools.patch
# Resolve members of go/types aliases without changing the public API.
Patch2001:      2001-resolve-type-alias-members.patch

BuildRequires:  go >= 1.23
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/gostaticanalysis/comment)
BuildRequires:  go(golang.org/x/tools)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/gostaticanalysis/comment)
Requires:       go(golang.org/x/tools)

%description
This package provides helpers for Go syntax, types, SSA and analysis passes.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
