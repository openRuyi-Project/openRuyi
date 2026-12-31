# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           webbrowser
%define go_import_path  github.com/toqueteos/webbrowser

Name:           go-github-toqueteos-webbrowser
Version:        1.2.1
Release:        %autorelease
Summary:        Default browser launcher for Go
License:        MIT
URL:            https://github.com/toqueteos/webbrowser
#!RemoteAsset:  sha256:933772fff1332cf63f9f9808d79a63b48f537cd1b9001b259d2bfbe17d9c41c6
Source0:        https://github.com/toqueteos/webbrowser/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Webbrowser opens URLs in the default browser using the desktop and
operating-system launch facilities.

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
