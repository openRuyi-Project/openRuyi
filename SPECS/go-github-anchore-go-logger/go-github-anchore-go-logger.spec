# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-logger
%define go_import_path  github.com/anchore/go-logger
%define commit_id       07ae343dd72281f55acd9e2a1277c2a1cdb46d21

Name:           go-github-anchore-go-logger
Version:        0+git20250318.07ae343
Release:        %autorelease
Summary:        Go library for github.com/anchore/go-logger
License:        Apache-2.0
URL:            https://github.com/anchore/go-logger
#!RemoteAsset:  sha256:993486622e278b1ef8c32a47dfb7e516e72012c68629ebc4fe0d0a07b0868728
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n go-logger-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/mgutz/ansi)
BuildRequires:  go(github.com/scylladb/go-set)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/term)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/google/uuid)
Requires:       go(github.com/mgutz/ansi)
Requires:       go(github.com/scylladb/go-set)
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(github.com/stretchr/testify)
Requires:       go(golang.org/x/term)

%description
This package provides the Go library source for github.com/anchore/go-logger.

%files
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
