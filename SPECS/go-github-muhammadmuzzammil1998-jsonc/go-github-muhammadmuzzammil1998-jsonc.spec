# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           jsonc
%define go_import_path  github.com/muhammadmuzzammil1998/jsonc

Name:           go-github-muhammadmuzzammil1998-jsonc
Version:        1.0.0
Release:        %autorelease
Summary:        JSON with comments (JSONC) conversion library for Go
License:        MIT
URL:            https://github.com/muhammadmuzzammil1998/jsonc
#!RemoteAsset:  sha256:1f722f24e86f274777f703b46beef223ddf2a3c8c2baf5024a7eb9ee8706169c
Source0:        https://github.com/muhammadmuzzammil1998/jsonc/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
jsonc provides utilities to strip single-line and block comments from JSONC
inputs, validate resulting JSON, and unmarshal JSONC data in Go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
