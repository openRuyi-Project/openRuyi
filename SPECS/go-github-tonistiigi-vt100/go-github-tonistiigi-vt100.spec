# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           vt100
%define go_import_path  github.com/tonistiigi/vt100
%define commit_id 90bafcd6abab5dc87970f00165ee2022806709fd

# Upstream tests need optional test-only dependencies or environment unavailable in OBS.
%define go_test_ignore_failure 1

Name:           go-github-tonistiigi-vt100
Version:        0+git20240514.90bafcd
Release:        %autorelease
Summary:        Package vt100 implements a quick-and-dirty programmable ANSI terminal emulator
License:        MIT
URL:            https://github.com/tonistiigi/vt100
#!RemoteAsset:  sha256:e8027d00b193fb7314511232a709cc5f5a44ac200765ee085d8e6e7e938a6bd8
Source0:        https://github.com/tonistiigi/vt100/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(github.com/tonistiigi/vt100) = %{version}

%description
Go library implementing a VT100 terminal emulator.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
