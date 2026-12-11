# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           validator
%define go_import_path  gopkg.in/validator.v2

Name:           go-gopkg-validator.v2
Version:        2.0.1
Release:        %autorelease
Summary:        Value and structure validation for Go
License:        Apache-2.0
URL:            https://github.com/go-validator/validator
#!RemoteAsset:  sha256:751ed713007ee7df13fed19bd3d892c353d1158406982af2e7f8e9f19b018b9e
Source0:        https://github.com/go-validator/validator/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/kr/pretty)
BuildRequires:  go(github.com/kr/text)
BuildRequires:  go(gopkg.in/check.v1)

Provides:       go(%{go_import_path}) = %{version}

%description
Validator checks values and structure fields using validation rules
expressed in struct tags, including ranges, lengths, and regular expressions.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
