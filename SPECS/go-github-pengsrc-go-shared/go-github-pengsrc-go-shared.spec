# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-shared
%define go_import_path  github.com/pengsrc/go-shared
%define commit_id       1999055a4a14e23c8c441fbbfbbd2635998fd71a

Name:           go-github-pengsrc-go-shared
Version:        0+git20261212.1999055
Release:        %autorelease
Summary:        Shared Go conversion and configuration utilities
License:        Apache-2.0
URL:            https://github.com/pengsrc/go-shared
#!RemoteAsset:  sha256:874a0d9f9bb4e90deaf141a01dfdc0e9693511c7bf542255965fc9f80335c5ac
Source0:        https://github.com/pengsrc/go-shared/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# log: pass literal messages through a constant format
Patch2000:      2000-literal-log-message.patch
# tests: give the logger context a valid parent
Patch2001:      2001-use-valid-context-parent.patch

BuildRequires:  go
BuildRequires:  tzdata
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/Jeffail/gabs)
BuildRequires:  go(github.com/stretchr/testify/assert)

Provides:       go(%{go_import_path}) = %{version}

%description
Go-shared provides reusable helpers for conversion, configuration,
JSON, time handling, and other application support tasks.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
