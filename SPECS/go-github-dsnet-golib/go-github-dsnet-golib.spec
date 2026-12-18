# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           golib
%define go_import_path  github.com/dsnet/golib
%define commit_id       1ea1667757804fdcccc5a1810e09aba618885ac2

Name:           go-github-dsnet-golib
Version:        0+git20171103.1ea1667
Release:        %autorelease
Summary:        Go library for github.com/dsnet/golib
License:        BSD-2-Clause
URL:            https://github.com/dsnet/golib
#!RemoteAsset:  sha256:8526f0be4ba8ab249f8d4c251c4a426e0a31c5a9aa7faf513af0aff8e2652cf0
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n golib-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp/cmp)

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/dsnet/golib.

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
