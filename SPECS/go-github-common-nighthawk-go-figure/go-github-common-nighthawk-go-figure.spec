# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-figure
%define go_import_path  github.com/common-nighthawk/go-figure
%define commit_id       734e95fb86be9194fff173d46130cf717d719dd1

Name:           go-github-common-nighthawk-go-figure
Version:        0+git20261128.734e95f
Release:        %autorelease
Summary:        ASCII art FIGlet banner generator library for Go
License:        MIT
URL:            https://github.com/common-nighthawk/go-figure
#!RemoteAsset:  sha256:5df431aed33ea6c2d748c282e831b487d6f7ce7822857f673ab4054920ba95ec
Source0:        https://github.com/common-nighthawk/go-figure/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Disable Go 1.26 vet checks on legacy ExampleAlphabet doc test naming.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
go-figure is a pure-Go library for rendering text into ASCII art using
embedded FIGlet fonts.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
