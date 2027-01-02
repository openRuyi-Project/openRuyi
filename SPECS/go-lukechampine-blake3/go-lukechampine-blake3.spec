# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           blake3
%define go_import_path  lukechampine.com/blake3

Name:           go-lukechampine-blake3
Version:        1.1.6
Release:        %autorelease
Summary:        Go library for lukechampine.com/blake3
License:        MIT
URL:            https://github.com/lukechampine/blake3
#!RemoteAsset:  sha256:86aed0ea644eb209a477000d6f1f4ac26b8e7cb576b8850ace4ebd278c8c322c
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/klauspost/cpuid/v2)
BuildRequires:  go(github.com/mmcloughlin/avo)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/klauspost/cpuid/v2)
Requires:       go(github.com/mmcloughlin/avo)

%description
This package provides the Go library source for lukechampine.com/blake3.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
