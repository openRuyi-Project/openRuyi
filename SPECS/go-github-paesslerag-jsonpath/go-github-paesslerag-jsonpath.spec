# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           jsonpath
%define go_import_path  github.com/PaesslerAG/jsonpath

Name:           go-github-paesslerag-jsonpath
Version:        0.1.1
Release:        %autorelease
Summary:        JSONPath expression evaluator built on gval
License:        BSD-3-Clause
URL:            https://github.com/PaesslerAG/jsonpath
#!RemoteAsset:  sha256:8d150dfdc8228cb68dbcb2a0d146e07bb2a87960c6b3855fa27ed9551ff686e8
Source0:        https://github.com/PaesslerAG/jsonpath/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/PaesslerAG/gval)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/PaesslerAG/gval)

%description
github.com/PaesslerAG/jsonpath evaluates JSONPath queries and wildcards on
Go data structures on top of github.com/PaesslerAG/gval.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
