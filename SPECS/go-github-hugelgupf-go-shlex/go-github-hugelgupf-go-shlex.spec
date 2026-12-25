# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-shlex
%define go_import_path  github.com/hugelgupf/go-shlex
%define commit_id c80c9d0918fa54a08cabaf0746281e58d2521d7b

Name:           go-github-hugelgupf-go-shlex
Version:        0+git20200702.c80c9d0
Release:        %autorelease
Summary:        Shell-style lexical analysis for Go
License:        BSD-3-Clause
URL:            https://github.com/hugelgupf/go-shlex
#!RemoteAsset:  sha256:00411151fd5884cabfc5ac203741a085b389a1e78502fd5612158c9d0af9371a
Source0:        https://github.com/hugelgupf/go-shlex/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/anmitsu/go-shlex)
BuildRequires:  go(github.com/google/shlex)

Provides:       go(%{go_import_path}) = %{version}

%description
This package splits and scans shell-style words and quoted strings.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
