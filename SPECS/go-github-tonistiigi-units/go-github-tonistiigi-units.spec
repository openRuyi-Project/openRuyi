# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           units
%define go_import_path  github.com/tonistiigi/units
%define commit_id 6950e57a87eaf136bbe44ef2ec8e75b9e3569de2

Name:           go-github-tonistiigi-units
Version:        0+git20180711.6950e57
Release:        %autorelease
Summary:        Simple byte size formatting
License:        MIT
URL:            https://github.com/tonistiigi/units
#!RemoteAsset:  sha256:03ff6a7216a0498f34bc99302f3d239f90f82c298569b190355fa23463848d48
Source0:        https://github.com/tonistiigi/units/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify/assert)

Provides:       go(github.com/tonistiigi/units) = %{version}

%description
Go library for formatting and parsing byte sizes.

%v is equal to %g

%files
%doc readme.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
