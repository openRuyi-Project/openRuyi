# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           timestamp
%define go_import_path  github.com/digitorus/timestamp
%define commit_id       c45532741eeac6f5fd2abe6bb323d36942c5c02d

Name:           go-github-digitorus-timestamp
Version:        0+git20261128.c455327
Release:        %autorelease
Summary:        RFC 3161 Time-Stamp Protocol (TSP) library for Go
License:        BSD-2-Clause
URL:            https://github.com/digitorus/timestamp
#!RemoteAsset:  sha256:a6475760e32e0082fb09fa0d71ca45cc6c24de2e4016602bf4522315bf637c47
Source0:        https://github.com/digitorus/timestamp/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Skip ExampleCreateRequest_ParseResponse which dials freetsa.org; timestamp_example_test.go also fails Go 1.26 vet.
BuildOption(check):  -vet=off -skip '^ExampleCreateRequest_ParseResponse$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/digitorus/pkcs7)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/digitorus/pkcs7)

%description
timestamp implements creation, parsing, and verification of RFC 3161
Time-Stamp Protocol (TSP) requests and responses in Go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
