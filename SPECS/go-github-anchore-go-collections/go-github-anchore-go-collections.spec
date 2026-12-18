# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-collections
%define go_import_path  github.com/anchore/go-collections
%define commit_id       a3c352120e8cde69870991751bacf278b33a68d3

Name:           go-github-anchore-go-collections
Version:        0+git20251016.a3c3521
Release:        %autorelease
Summary:        Go library for github.com/anchore/go-collections
License:        Apache-2.0
URL:            https://github.com/anchore/go-collections
#!RemoteAsset:  sha256:8567e63dd484544b19e2e7608d9459f5bdaabc7c563114c4854540fa91f626db
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n go-collections-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/stretchr/testify)

%description
This package provides the Go library source for github.com/anchore/go-collections.

%files
%doc CONTRIBUTING.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
