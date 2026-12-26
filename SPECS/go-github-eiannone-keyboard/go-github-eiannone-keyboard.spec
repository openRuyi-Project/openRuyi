# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           keyboard
%define go_import_path  github.com/eiannone/keyboard
%define commit_id 0d226195f2038e282bb90d2e24f7f29aa7c5b210

Name:           go-github-eiannone-keyboard
Version:        0+git20220611.0d22619
Release:        %autorelease
Summary:        Simple library to listen for keystrokes from the keyboard
License:        MIT
URL:            https://github.com/eiannone/keyboard
#!RemoteAsset:  sha256:87e75b3c7c69d971700b0af402f33ce6147606012552738ea3ddad10f926f917
Source0:        https://github.com/eiannone/keyboard/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/sys)

Provides:       go(github.com/eiannone/keyboard) = %{version}

Requires:       go(golang.org/x/sys)

%description
Go library for reading keyboard input and detecting key events.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
