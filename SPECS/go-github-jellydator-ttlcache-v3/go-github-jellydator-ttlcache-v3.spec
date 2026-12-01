# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           ttlcache
%define go_import_path  github.com/jellydator/ttlcache/v3

Name:           go-github-jellydator-ttlcache-v3
Version:        3.4.1
Release:        %autorelease
Summary:        In-memory cache with expiration for Go
License:        MIT
URL:            https://github.com/jellydator/ttlcache
#!RemoteAsset:  sha256:b86efba1e5eefb58388f966446ea52346ab36c563a5114ba804d41933fe9f691
Source0:        https://github.com/jellydator/ttlcache/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.uber.org/goleak)
BuildRequires:  go(golang.org/x/sync)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(golang.org/x/sync)

%description
TTLCache provides a concurrent in-memory cache with item expiration,
event callbacks, eviction and cache loading support.

%prep -a
# These examples are independent application modules with local import paths.
rm -rf examples

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
