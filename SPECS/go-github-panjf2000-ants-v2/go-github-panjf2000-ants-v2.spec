# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           ants
%define go_import_path  github.com/panjf2000/ants/v2

Name:           go-github-panjf2000-ants-v2
Version:        2.12.1
Release:        %autorelease
Summary:        Reusable goroutine pools for Go
License:        MIT
URL:            https://github.com/panjf2000/ants
#!RemoteAsset:  sha256:5ba95e717cde6468c09bb5afd8aed823dbd940dcd788b8f37166b568372132f1
Source0:        https://github.com/panjf2000/ants/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sync/errgroup)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

%description
Ants manages reusable goroutine pools with configurable capacity and
blocking behavior for concurrent task execution.

%files
%doc README.md README_ZH.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
