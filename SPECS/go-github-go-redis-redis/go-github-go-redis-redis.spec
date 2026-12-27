# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-redis
%define go_import_path  github.com/redis/go-redis/v9
# These tests need the unpackaged github.com/bsm/ginkgo/v2, and most of them also
# need a running Redis server. The packages are still compiled in %check.
%define go_test_exclude %{shrink:
    %{go_import_path}
    %{go_import_path}/internal
    %{go_import_path}/internal/hashtag
    %{go_import_path}/internal/hscan
    %{go_import_path}/internal/pool
    %{go_import_path}/internal/proto
}
# These are separate modules or examples.
%define go_test_exclude_glob %{shrink:
    %{go_import_path}/doctests*
    %{go_import_path}/example*
    %{go_import_path}/extra*
    %{go_import_path}/internal/customvet*
}

Name:           go-github-go-redis-redis
Version:        9.18.0
Release:        %autorelease
Summary:        Redis Go client
License:        BSD-2-Clause
URL:            https://github.com/redis/go-redis
#!RemoteAsset:  sha256:d1399106b1d308019858e76c11edd5df44a6957e9a303e14b659aba4ffa71b5d
Source0:        https://github.com/redis/go-redis/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Newer go vet rejects the non-constant format strings in the logging calls.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/cespare/xxhash/v2)
BuildRequires:  go(github.com/dgryski/go-rendezvous)
BuildRequires:  go(github.com/zeebo/xxh3)
BuildRequires:  go(go.uber.org/atomic)

Requires:       go(github.com/cespare/xxhash/v2)
Requires:       go(github.com/dgryski/go-rendezvous)
Requires:       go(github.com/zeebo/xxh3)
Requires:       go(go.uber.org/atomic)

%description
go-redis is the official Redis client library for
the Go programming language. It offers a straightforward
interface for interacting with Redis servers.

%check -a
%{go_common}
cd %{_builddir}/go/src/%{go_import_path}
%__go build %{go_import_path}

%files
%license LICENSE*
%doc README*
%{go_sys_gopath}/%{go_import_path}
%exclude %{go_sys_gopath}/%{go_import_path}/example
%exclude %{go_sys_gopath}/%{go_import_path}/extra
%exclude %{go_sys_gopath}/%{go_import_path}/internal/customvet

%changelog
%autochangelog
