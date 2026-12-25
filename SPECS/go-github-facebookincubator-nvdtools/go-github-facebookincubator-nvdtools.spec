# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           nvdtools
%define go_import_path  github.com/facebookincubator/nvdtools

Name:           go-github-facebookincubator-nvdtools
Version:        0.1.5
Release:        %autorelease
Summary:        Go library for github.com/facebookincubator/nvdtools
License:        Apache-2.0
URL:            https://github.com/facebookincubator/nvdtools
#!RemoteAsset:  sha256:78265d34f934df76407019dfe242424587b6c87f3bd359141d0ffef7c48172a8
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/BurntSushi/toml)
BuildRequires:  go(github.com/andreyvit/diff)
BuildRequires:  go(github.com/dgrijalva/jwt-go/v4)
BuildRequires:  go(github.com/facebookincubator/flog)
BuildRequires:  go(github.com/go-sql-driver/mysql)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(golang.org/x/sync)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/BurntSushi/toml)
Requires:       go(github.com/andreyvit/diff)
Requires:       go(github.com/dgrijalva/jwt-go/v4)
Requires:       go(github.com/facebookincubator/flog)
Requires:       go(github.com/go-sql-driver/mysql)
Requires:       go(github.com/pkg/errors)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)
Requires:       go(github.com/stretchr/testify)
Requires:       go(golang.org/x/oauth2)
Requires:       go(golang.org/x/sync)

%description
This package provides the Go library source for github.com/facebookincubator/nvdtools.

%files
%doc CONTRIBUTING.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
