# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           monkit
%define go_import_path  github.com/spacemonkeygo/monkit/v3
%define commit_id       eb24eb1093689fb3994eb1a84b8a82edfb63e0e7

Name:           go-github-spacemonkeygo-monkit-v3
Version:        0+git20261212.eb24eb1
Release:        %autorelease
Summary:        Application instrumentation for Go
License:        Apache-2.0
URL:            https://github.com/spacemonkeygo/monkit
#!RemoteAsset:  sha256:ce95e76902fd37675364014c485e4dae2525333c7748bbb8fb41bd37d35a2b25
Source0:        https://github.com/spacemonkeygo/monkit/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Monkit collects runtime observations, function traces, and statistics
for instrumenting Go applications.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
