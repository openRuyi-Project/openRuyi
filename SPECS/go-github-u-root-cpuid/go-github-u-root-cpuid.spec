# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           cpuid
%define go_import_path  github.com/u-root/cpuid
%define commit_id       cc5fe81d966c7cf0bf292180a7c13c50f28ec411

Name:           go-github-u-root-cpuid
Version:        0+git20250320.cc5fe81
Release:        %autorelease
Summary:        CPU identification and cache information for Go
License:        BSD-3-Clause
URL:            https://github.com/u-root/cpuid
#!RemoteAsset:  sha256:82832013f04c7e4332b8234fef413c6115fe7e22941432af6f605660923c322f
Source0:        https://github.com/u-root/cpuid/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Cpuid identifies processor capabilities, topology and cache information
for system utilities.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
