# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go
%define go_import_path  github.com/catppuccin/go

Name:           go-github-catppuccin-go
Version:        0.3.0
Release:        %autorelease
Summary:        Catppuccin color palettes for Go
License:        MIT
URL:            https://github.com/catppuccin/go
#!RemoteAsset:  sha256:b46820efc0378d1af3f29a7994bc1de350aa21c9501f5635b387772721fac0ca
Source0:        https://github.com/catppuccin/go/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/catppuccin/go) = %{version}

%description
Soothing pastel Catppuccin color palettes (Latte, Frappe, Macchiato, and Mocha)
exposed as a Go library.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
