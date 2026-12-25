# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           goversion
%define go_import_path  github.com/kastenhq/goversion
%define commit_id       93b2f8823953b38b577da3d13848b37404b4fe5a

Name:           go-github-kastenhq-goversion
Version:        0+git20230811.93b2f88
Release:        %autorelease
Summary:        Go library for github.com/kastenhq/goversion
License:        BSD-3-Clause
URL:            https://github.com/kastenhq/goversion
#!RemoteAsset:  sha256:3bd28447478827285514c52732b563d494cfb7c1f2d1bf72ace80328aaf6cd51
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n goversion-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/kastenhq/goversion.

%prep -a
# Update canonical import comment and internal version import to match fork GOPATH layout.
sed -i 's|^package main // import "rsc.io/goversion"|package main|; s|"rsc.io/goversion/version"|"github.com/kastenhq/goversion/version"|' main.go

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
