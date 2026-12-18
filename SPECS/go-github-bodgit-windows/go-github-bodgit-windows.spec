# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           windows
%define go_import_path  github.com/bodgit/windows

Name:           go-github-bodgit-windows
Version:        1.0.1
Release:        %autorelease
Summary:        Go library for github.com/bodgit/windows
License:        BSD-3-Clause
URL:            https://github.com/bodgit/windows
#!RemoteAsset:  sha256:c838ad73c7313a660a897fc7af14094511be443b40622a43cdd7de70fdeda69c
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/bodgit/windows.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
