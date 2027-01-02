# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-keyring
%define go_import_path  github.com/zalando/go-keyring

Name:           go-github-zalando-go-keyring
Version:        0.2.8
Release:        %autorelease
Summary:        Cross-platform Go library for managing system keyring secrets
License:        MIT
URL:            https://github.com/zalando/go-keyring
#!RemoteAsset:  sha256:cebd2578aadea6780d98c3755d8ffe40f411d3e349bcaee5b0050b5ccd5b0c5b
Source0:        https://github.com/zalando/go-keyring/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Skip Secret Service tests that require a running D-Bus session daemon.
BuildOption(check):  -skip '^(TestSet|TestGet|TestDelete)'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/godbus/dbus/v5)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/godbus/dbus/v5)

%description
go-keyring provides an OS-agnostic Go API for storing, retrieving, and
deleting secrets in the system keyring via the freedesktop Secret Service
D-Bus interface on Linux.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
