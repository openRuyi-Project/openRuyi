# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           sudo
%define go_import_path  github.com/zeebo/sudo

Name:           go-github-zeebo-sudo
Version:        1.0.2
Release:        %autorelease
Summary:        Reflection access helpers for Go
License:        MIT
URL:            https://github.com/zeebo/sudo
#!RemoteAsset:  sha256:34f0baddcee2f6e09985b342e9ef40288e90a2ee6a2fc43b9605a5100bfbdd05
Source0:        https://github.com/zeebo/sudo/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Sudo provides reflection helpers for accessing otherwise restricted
values in Go data structures.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
