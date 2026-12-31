# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           freeport
%define go_import_path  github.com/phayes/freeport
%define commit_id       74d24b5ae9f58fbe4057614465b11352f71cdbea

Name:           go-github-phayes-freeport
Version:        0+git20261129.74d24b5
Release:        %autorelease
Summary:        Find free TCP ports on the local host for Go tests
License:        BSD-3-Clause
URL:            https://github.com/phayes/freeport
#!RemoteAsset:  sha256:4af5e334311d8914b7213c0d6812fb5fb40a0a057f98e27409501572830156d4
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/phayes/freeport) = %{version}

%description
freeport asks the kernel for available ephemeral TCP ports so Go tests and local
services can bind without port collisions.

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
