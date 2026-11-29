# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gval
%define go_import_path  github.com/PaesslerAG/gval

Name:           go-github-paesslerag-gval
Version:        1.0.0
Release:        %autorelease
Summary:        Expression evaluation library in Go
License:        BSD-3-Clause
URL:            https://github.com/PaesslerAG/gval
#!RemoteAsset:  sha256:ff622cd0be4a8680ab710306f6ac36e17e2a52b7668c9d2fd159672128827e54
Source0:        https://github.com/PaesslerAG/gval/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.13+ strconv parses hex floats natively, making legacy Hex_float failure assertion obsolete.
BuildOption(check):  -skip '^TestParsingFailure$'

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
github.com/PaesslerAG/gval evaluates arithmetic, logical, selector, and custom
expressions dynamically in Go.

%prep -a
# Remove vendored dependencies and example_test.go (breaks cycle with downstream jsonpath).
rm -rf vendor example_test.go

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
