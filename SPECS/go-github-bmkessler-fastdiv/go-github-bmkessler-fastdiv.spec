# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           fastdiv
%define go_import_path  github.com/bmkessler/fastdiv
%define commit_id       41d5178f204490636154dfa541de575f0abb27bd

Name:           go-github-bmkessler-fastdiv
Version:        0+git20261212.41d5178
Release:        %autorelease
Summary:        Fast integer division for Go
License:        MIT
URL:            https://github.com/bmkessler/fastdiv
#!RemoteAsset:  sha256:3b336253ebdbc4ceffda8d834635128731af8947eefe038ff09a4a2ed0afdc22
Source0:        https://github.com/bmkessler/fastdiv/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Fastdiv precomputes parameters for repeated division, remainder, and
divisibility checks with divisors selected at runtime.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
