# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           oauth
%define go_import_path  github.com/cli/oauth

Name:           go-github-cli-oauth
Version:        1.3.0
Release:        %autorelease
Summary:        OAuth Device and Web Application flow library for Go CLI tools
License:        MIT
URL:            https://github.com/cli/oauth
#!RemoteAsset:  sha256:5f67fb9452e4266b2cbcc276691ed0439b07951ba2f0f7a75f9af5fd059aaa4f
Source0:        https://github.com/cli/oauth/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/cli/browser)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/cli/browser)

%description
github.com/cli/oauth provides OAuth Device flow and localhost Web Application
flow implementations for command-line Go applications, including token refresh
support.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
