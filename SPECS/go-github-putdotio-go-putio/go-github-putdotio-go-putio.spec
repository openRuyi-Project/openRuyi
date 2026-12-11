# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-putio
%define go_import_path  github.com/putdotio/go-putio

Name:           go-github-putdotio-go-putio
Version:        1.7.4
Release:        %autorelease
Summary:        Put.io API client for Go
License:        MIT
URL:            https://github.com/putdotio/go-putio
#!RemoteAsset:  sha256:04519aa3bcd477f630b910876076d3628feec1401524de472d8357bcba1d1c3a
Source0:        https://github.com/putdotio/go-putio/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/oauth2)

%description
This library provides a Go client for the Put.io API, including files,
transfers, account information, and sharing operations.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
