# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           testfs
%define go_import_path  github.com/caarlos0/testfs

Name:           go-github-caarlos0-testfs
Version:        0.4.4
Release:        %autorelease
Summary:        Filesystem test fixtures for Go
License:        MIT
URL:            https://github.com/caarlos0/testfs
#!RemoteAsset:  sha256:08dcfbcfa5b7788fcccb6779aa25d5ae762aa139425b34c39ee76fbd8d5fad24
Source0:        https://github.com/caarlos0/testfs/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Testfs provides helpers for creating and inspecting filesystem fixtures.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
