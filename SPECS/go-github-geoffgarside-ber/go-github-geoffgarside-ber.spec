# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           ber
%define go_import_path  github.com/geoffgarside/ber

Name:           go-github-geoffgarside-ber
Version:        1.2.0
Release:        %autorelease
Summary:        ASN.1 Basic Encoding Rules for Go
License:        BSD-3-Clause
URL:            https://github.com/geoffgarside/ber
#!RemoteAsset:  sha256:12d9d59042d734eac5f98faef665340c880810388bc594960341cb6e48b32635
Source0:        https://github.com/geoffgarside/ber/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package extends Go's ASN.1 encoding support with Basic Encoding
Rules for applications such as SNMP clients.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
