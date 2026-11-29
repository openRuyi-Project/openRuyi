# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-app-paths
%define go_import_path  github.com/muesli/go-app-paths

Name:           go-github-muesli-go-app-paths
Version:        0.2.2
Release:        %autorelease
Summary:        Platform-specific application data, cache, and config directories in Go
License:        MIT
URL:            https://github.com/muesli/go-app-paths
#!RemoteAsset:  sha256:34b401768bd315eb15f4ec5dfbd554190ed64030a795cb2a6719faeff23956b4
Source0:        https://github.com/muesli/go-app-paths/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# TestConfigLookups requires /etc/ssh/sshd_config to exist in the build sandbox.
BuildOption(check):  -skip '^TestConfigLookups$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/mitchellh/go-homedir)

Provides:       go(github.com/muesli/go-app-paths) = %{version}

Requires:       go(github.com/mitchellh/go-homedir)

%description
go-app-paths resolves XDG Base Directory and platform-standard paths for user
configuration, cache, and data directories in Go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
