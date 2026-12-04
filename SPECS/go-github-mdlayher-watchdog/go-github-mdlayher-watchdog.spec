# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           watchdog
%define go_import_path  github.com/mdlayher/watchdog
%define commit_id       49be0df7b3b56f213a75fc06a9a657332f64d11a

Name:           go-github-mdlayher-watchdog
Version:        0+git20261202.49be0df7b3b5
Release:        %autorelease
Summary:        Linux hardware watchdog control for Go
License:        MIT
URL:            https://github.com/mdlayher/watchdog
#!RemoteAsset:  sha256:ce9de05540859d087fbef7fc0dc2cce5d11b31b392121d3a08be6cb1deca06a9
Source0:        https://github.com/mdlayher/watchdog/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/sys)

Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/sys)

%description
Watchdog provides a Go interface for opening, pinging, configuring, and
disarming Linux hardware watchdog devices.

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
