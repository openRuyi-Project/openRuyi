# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           sdnotify
%define go_import_path  github.com/mdlayher/sdnotify

Name:           go-github-mdlayher-sdnotify
Version:        1.0.0
Release:        %autorelease
Summary:        Systemd service notifications for Go
License:        MIT
URL:            https://github.com/mdlayher/sdnotify
#!RemoteAsset:  sha256:5d7b2bc08a6fc16741cffa95082e30bc1bdc0ad17e405ffa0cd0ba778ec942a1
Source0:        https://github.com/mdlayher/sdnotify/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp/cmp)

Provides:       go(%{go_import_path}) = %{version}

%description
Sdnotify sends readiness, status and watchdog notifications to systemd.

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
