# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           wildmatch-go
%define go_import_path  github.com/becheran/wildmatch-go

Name:           go-github-becheran-wildmatch-go
Version:        1.0.0
Release:        %autorelease
Summary:        Go library for github.com/becheran/wildmatch-go
License:        MIT
URL:            https://github.com/becheran/wildmatch-go
#!RemoteAsset:  sha256:5952f3e3319e902f04db7eaff7b9669425df22b983cde3a76018d7e01e8524a1
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/becheran/wildmatch-go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
