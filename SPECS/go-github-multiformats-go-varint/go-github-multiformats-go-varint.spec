# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-varint
%define go_import_path  github.com/multiformats/go-varint

Name:           go-github-multiformats-go-varint
Version:        0.0.6
Release:        %autorelease
Summary:        Go library for github.com/multiformats/go-varint
License:        MIT
URL:            https://github.com/multiformats/go-varint
#!RemoteAsset:  sha256:dc7c162a1d625cfeac834a257ac37d2caed397e2056792bd6587e31f77e0a3fc
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/multiformats/go-varint.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
