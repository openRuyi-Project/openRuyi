# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           acmd
%define go_import_path  github.com/cristalhq/acmd

Name:           go-github-cristalhq-acmd
Version:        0.12.0
Release:        %autorelease
Summary:        Command line applications with subcommands for Go
License:        MIT
URL:            https://github.com/cristalhq/acmd
#!RemoteAsset:  sha256:ee53f5d8f27a5d6e3b553bcdc792545a3dfad60c3e28798d85ba02ba3f47f029
Source0:        https://github.com/cristalhq/acmd/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Acmd provides command dispatch, argument parsing, and help formatting
for Go command line applications.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
