# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           sysutil
%define go_import_path  github.com/chromedp/sysutil

Name:           go-github-chromedp-sysutil
Version:        1.1.0
Release:        %autorelease
Summary:        System utilities for Chrome automation
License:        MIT
URL:            https://github.com/chromedp/sysutil
#!RemoteAsset:  sha256:81b35c81c6bbaf066854261442a685a41ee27731e8c3aec388ba26632f70dba6
Source0:        https://github.com/chromedp/sysutil/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides operating-system utilities used by chromedp.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
