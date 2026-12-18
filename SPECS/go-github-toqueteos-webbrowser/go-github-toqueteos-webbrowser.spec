# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           webbrowser
%define go_import_path  github.com/toqueteos/webbrowser
%define commit_id       61d813c78cf227bf6d3c07ed05214ad7b665a6fd

Name:           go-github-toqueteos-webbrowser
Version:        1.2.1~0.git20250718.61d813c
Release:        %autorelease
Summary:        Go library for github.com/toqueteos/webbrowser
License:        MIT
URL:            https://github.com/toqueteos/webbrowser
#!RemoteAsset:  sha256:d3b9afe99e7df7e67bc71016e0e1840d3de3c76f29454772b8e9130ae2b745c0
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n webbrowser-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/toqueteos/webbrowser.

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
