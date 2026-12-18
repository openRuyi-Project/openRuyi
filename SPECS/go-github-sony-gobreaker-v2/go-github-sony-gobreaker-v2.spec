# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gobreaker
%define go_import_path  github.com/sony/gobreaker/v2

Name:           go-github-sony-gobreaker-v2
Version:        2.4.0
Release:        %autorelease
Summary:        Circuit breaker implementation for Go
License:        MIT
URL:            https://github.com/sony/gobreaker
#!RemoteAsset:  sha256:f03475b8c44b415aa4edaa17075c91cd8a70b2523ffe5108a4cbb63167557380
Source0:        https://github.com/sony/gobreaker/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

%description
Gobreaker implements circuit breakers that track failures and control
requests to services that may be unavailable.

%prep -a
# Package the complete v2 module from this monorepo archive.
cp LICENSE v2/
cp README.md v2/
find . -maxdepth 1 -mindepth 1 -not -name v2 -exec rm -rf {} +
shopt -s dotglob
mv v2/* .
rmdir v2
# Redis support is a separately versioned optional module.
rm -rf redis

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
