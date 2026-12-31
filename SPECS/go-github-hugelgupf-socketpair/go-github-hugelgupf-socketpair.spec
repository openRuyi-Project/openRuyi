# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           socketpair
%define go_import_path  github.com/hugelgupf/socketpair
%define commit_id 05d35a94e71444d53460c2b34dfb3dc87c99d0bd

Name:           go-github-hugelgupf-socketpair
Version:        0+git20190730.05d35a9
Release:        %autorelease
Summary:        Connected local socket pairs for Go
License:        BSD-3-Clause
URL:            https://github.com/hugelgupf/socketpair
#!RemoteAsset:  sha256:3aec3f3f8bac49d8b411e41168a1493420e267cb1367114270e9070c2a915f6d
Source0:        https://github.com/hugelgupf/socketpair/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Socketpair creates connected local socket pairs for interprocess I/O.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
