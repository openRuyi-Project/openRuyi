# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           apd
%define go_import_path  github.com/cockroachdb/apd/v3

Name:           go-github-cockroachdb-apd-v3
Version:        3.2.1
Release:        %autorelease
Summary:        Arbitrary-precision decimals for Go
License:        Apache-2.0
URL:            https://github.com/cockroachdb/apd
#!RemoteAsset:  sha256:cea16e1bb44065d353d6b1634d2eac62a7b5cf2085fc47dc6512a8c18d7b5138
Source0:        https://github.com/cockroachdb/apd/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# format: give left alignment precedence over zero padding
Patch2000:      2000-honor-left-alignment.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/lib/pq)

Provides:       go(%{go_import_path}) = %{version}

%description
APD implements arbitrary-precision decimal arithmetic with configurable
precision, rounding, and arithmetic condition handling.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
