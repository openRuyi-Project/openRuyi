# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           structs
%define go_import_path  github.com/zeebo/structs

Name:           go-github-zeebo-structs
Version:        1.0.2
Release:        %autorelease
Summary:        Structure field encoding helpers for Go
License:        MIT
URL:            https://github.com/zeebo/structs
#!RemoteAsset:  sha256:177b9825340a290e4947cab64435bad0053c7daec4a0eb3672afc3c8fcebe81f
Source0:        https://github.com/zeebo/structs/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/spf13/cast)
BuildRequires:  go(github.com/zeebo/assert)
BuildRequires:  go(github.com/zeebo/errs)

Provides:       go(%{go_import_path}) = %{version}

%description
Structs provides configurable field mapping and encoding helpers
for Go structures.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
