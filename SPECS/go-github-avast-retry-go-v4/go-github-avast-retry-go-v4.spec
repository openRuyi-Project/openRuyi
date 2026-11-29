# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           retry-go
%define go_import_path  github.com/avast/retry-go/v4

Name:           go-github-avast-retry-go-v4
Version:        4.7.0
Release:        %autorelease
Summary:        Simple retry mechanism library for Go (v4)
License:        MIT
URL:            https://github.com/avast/retry-go
#!RemoteAsset:  sha256:625a61e3117a8017051deee84f2054d1c5fb3bcaee6d51f8a75e0dac597da178
Source0:        https://github.com/avast/retry-go/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(%{go_import_path}) = %{version}

%description
retry-go/v4 is a Go library providing configurable retry loops, backoff
strategies, context cancellation, and retry hooks.

%prep -a
rm -rf examples

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
