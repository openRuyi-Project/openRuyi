# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           bitset
%define go_import_path  github.com/willf/bitset

Name:           go-github-willf-bitset
Version:        1.1.9
Release:        %autorelease
Summary:        Compact bit sets for Go
License:        BSD-3-Clause
URL:            https://github.com/willf/bitset
#!RemoteAsset:  sha256:0538859161ccc590da58d0107cf864584f22a8c6b167719502afd541a5fba034
Source0:        https://github.com/willf/bitset/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# tests: report errors without format interpretation
Patch2000:      2000-report-literal-test-errors.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This library implements compact sets of nonnegative integers with
efficient bit operations, iteration, and serialization.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
