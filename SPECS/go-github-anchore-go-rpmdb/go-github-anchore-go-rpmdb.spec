# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-rpmdb
%define go_import_path  github.com/anchore/go-rpmdb
%define commit_id       f77691e1faecfa8073e3c877bc198b8f8c01c750

Name:           go-github-anchore-go-rpmdb
Version:        0+git20250516.f77691e
Release:        %autorelease
Summary:        Go library for github.com/anchore/go-rpmdb
License:        MIT
URL:            https://github.com/anchore/go-rpmdb
#!RemoteAsset:  sha256:ff25c04cd89e027a6eb684d07f9d4f625254d6f2d3ced23f7d93d4bb8b1f04f7
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n go-rpmdb-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/glebarez/go-sqlite)
BuildRequires:  go(github.com/hashicorp/go-multierror)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/xerrors)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/glebarez/go-sqlite)
Requires:       go(github.com/hashicorp/go-multierror)
Requires:       go(github.com/stretchr/testify)
Requires:       go(golang.org/x/xerrors)

%description
This package provides the Go library source for github.com/anchore/go-rpmdb.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
