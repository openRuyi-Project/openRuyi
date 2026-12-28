# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           jsonpath
%define go_import_path  github.com/Intevation/jsonpath

Name:           go-github-intevation-jsonpath
Version:        0.2.1
Release:        %autorelease
Summary:        Go library for github.com/Intevation/jsonpath
License:        BSD-3-Clause
URL:            https://github.com/Intevation/jsonpath
#!RemoteAsset:  sha256:0a18175a07b191453a520061c80db7add0d54e982e4fe8e0724817c3e70a04fc
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/Intevation/gval)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/Intevation/gval)
Requires:       go(github.com/google/go-cmp)
Requires:       go(gopkg.in/yaml.v3)

%description
This package provides the Go library source for github.com/Intevation/jsonpath.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
