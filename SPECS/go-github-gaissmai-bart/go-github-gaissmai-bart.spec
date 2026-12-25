# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           bart
%define go_import_path  github.com/gaissmai/bart

Name:           go-github-gaissmai-bart
Version:        0.29.0
Release:        %autorelease
Summary:        IP prefix routing tables for Go
License:        MIT
URL:            https://github.com/gaissmai/bart
#!RemoteAsset:  sha256:3b9dd00294634071ee47356df905f5289928c7cce96a1a8aaa646809eb0183db
Source0:        https://github.com/gaissmai/bart/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
BART implements IPv4 and IPv6 prefix tables with longest-prefix matching,
lookup, insertion and deletion operations.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
