# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-mvn-version
%define go_import_path  github.com/masahiro331/go-mvn-version
%define commit_id       f4974fa13b8a1ebbba49cd61be8d6e06acd1e4b0

Name:           go-github-masahiro331-go-mvn-version
Version:        0+git20250131.f4974fa
Release:        %autorelease
Summary:        Go library for github.com/masahiro331/go-mvn-version
License:        Apache-2.0
URL:            https://github.com/masahiro331/go-mvn-version
#!RemoteAsset:  sha256:f57e4c996076a54862199ac0165019ba215839e1d9cce7b5d98b897b8329d5b2
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n go-mvn-version-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/hashicorp/go-multierror)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/xerrors)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/hashicorp/go-multierror)
Requires:       go(github.com/stretchr/testify)
Requires:       go(golang.org/x/xerrors)

%description
This package provides the Go library source for github.com/masahiro331/go-mvn-version.

%files
%doc README.md
%license LICENCE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
