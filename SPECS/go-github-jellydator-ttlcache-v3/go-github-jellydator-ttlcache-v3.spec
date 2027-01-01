# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           ttlcache
%define go_import_path  github.com/jellydator/ttlcache/v3

Name:           go-github-jellydator-ttlcache-v3
Version:        3.4.1
Release:        %autorelease
Summary:        Generic in-memory Go cache with item expiration and generics support
License:        MIT
URL:            https://github.com/jellydator/ttlcache
#!RemoteAsset:  sha256:b86efba1e5eefb58388f966446ea52346ab36c563a5114ba804d41933fe9f691
Source0:        https://github.com/jellydator/ttlcache/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Synchronize concurrent Start calls before stopping the cleaner in the test.
Patch2000:      2000-wait-for-concurrent-cache-starts.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.uber.org/goleak)
BuildRequires:  go(golang.org/x/sync)

Requires:       go(golang.org/x/sync)

%description
ttlcache/v3 is a concurrency-safe, generic in-memory cache library for Go
supporting per-item TTL expiration, loaders, capacity limits, and metrics.

%prep -a
rm -rf examples

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
