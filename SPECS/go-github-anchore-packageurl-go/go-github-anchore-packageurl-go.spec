# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           packageurl-go
%define go_import_path  github.com/anchore/packageurl-go
%define commit_id       d62adb6e1115573be4f8d003b0a3f65df281d05f

Name:           go-github-anchore-packageurl-go
Version:        0.1.1~0.git20250220.d62adb6
Release:        %autorelease
Summary:        Go library for github.com/anchore/packageurl-go
License:        MIT
URL:            https://github.com/anchore/packageurl-go
#!RemoteAsset:  sha256:8f2a92c83ff803b80e99f3aed3a50ef988ee337d93d4685b730df8af5c7c8bc5
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n packageurl-go-%{commit_id}
# Upstream archive omits external purl-spec fixture testdata/test-suite-data.json.
BuildOption(check):  -skip '^TestFromStringExamples$|^TestToStringExamples$|^TestStringer$'

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/anchore/packageurl-go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
