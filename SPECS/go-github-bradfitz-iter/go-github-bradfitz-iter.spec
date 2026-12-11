# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           iter
%define go_import_path  github.com/bradfitz/iter
%define commit_id       33e6a9893b0c090a6ba5a4227a98c4145c61d09a

Name:           go-github-bradfitz-iter
Version:        0+git20261212.33e6a98
Release:        %autorelease
Summary:        Integer range iteration for Go
License:        BSD-3-Clause
URL:            https://github.com/bradfitz/iter
#!RemoteAsset:  sha256:4a7f939ea80e63e9680c3e9108d3781586412813d07f9714ecdaf0db1c317621
Source0:        https://github.com/bradfitz/iter/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Iter provides compact helpers for iterating over an integer range
using Go range loops.

%files
%doc README.txt
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
