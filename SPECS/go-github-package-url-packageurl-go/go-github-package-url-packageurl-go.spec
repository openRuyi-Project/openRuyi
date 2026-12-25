# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           packageurl-go
%define go_import_path  github.com/package-url/packageurl-go

Name:           go-github-package-url-packageurl-go
Version:        0.1.3
Release:        %autorelease
Summary:        Go library for github.com/package-url/packageurl-go
License:        MIT
URL:            https://github.com/package-url/packageurl-go
#!RemoteAsset:  sha256:35491ff64ae37f789e9cee6ec3e33ba885cc7c7542ce0f92903eca0dfc298e6c
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Upstream archive omits external purl-spec fixture testdata/test-suite-data.json.
BuildOption(check):  -skip '^TestFromStringExamples$|^TestToStringExamples$|^TestStringer$'

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/package-url/packageurl-go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
