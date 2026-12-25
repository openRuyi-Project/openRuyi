# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-metro
%define go_import_path  github.com/dgryski/go-metro
%define commit_id edb8663e5e333c4ed72515a1507a363e70ed92ce

Name:           go-github-dgryski-go-metro
Version:        0+git20250106.edb8663
Release:        %autorelease
Summary:        MetroHash implementation for Go
License:        MIT
URL:            https://github.com/dgryski/go-metro
#!RemoteAsset:  sha256:9ba24cb7f5f2051c1c0a7f180ffe1e0b6d2ca391db48a18f3af93b87166c8991
Source0:        https://github.com/dgryski/go-metro/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package implements the MetroHash non-cryptographic hash functions.

%files
%doc README
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
