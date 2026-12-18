# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-redis
%define go_import_path  github.com/redis/go-redis/v9
# Root integration tests connect to live Redis clusters/sentinels (:6379);
# example/ contains standalone demo apps requiring uptrace-go/spew.
%define go_test_exclude %{shrink:
    %{go_import_path}
    %{go_import_path}/extra/rediscensus
    %{go_import_path}/internal/hscan
}

Name:           go-github-redis-go-redis-v9
Version:        9.7.3
Release:        %autorelease
Summary:        Redis Go client v9 and extra OpenTelemetry/command modules
License:        BSD-2-Clause
URL:            https://github.com/redis/go-redis
#!RemoteAsset:  sha256:5cba22b87ec271be20209e1a70139e8c85ae153769a011311496be5bf7181222
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/bsm/ginkgo/v2)
BuildRequires:  go(github.com/bsm/gomega)
BuildRequires:  go(github.com/cespare/xxhash/v2)
BuildRequires:  go(github.com/dgryski/go-rendezvous)
BuildRequires:  go(github.com/prometheus/client_golang)
BuildRequires:  go(go.opentelemetry.io/auto/sdk)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/attribute)
BuildRequires:  go(go.opentelemetry.io/otel/codes)
BuildRequires:  go(go.opentelemetry.io/otel/metric)
BuildRequires:  go(go.opentelemetry.io/otel/sdk)
BuildRequires:  go(go.opentelemetry.io/otel/semconv/v1.12.0)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(go.uber.org/zap)

Provides:       go(github.com/redis/go-redis/v9) = %{version}
Provides:       go(github.com/redis/go-redis/extra/rediscmd/v9) = %{version}
Provides:       go(github.com/redis/go-redis/extra/redisotel/v9) = %{version}
Provides:       go(github.com/redis/go-redis/extra/redisprometheus/v9) = %{version}

Requires:       go(github.com/cespare/xxhash/v2)
Requires:       go(github.com/dgryski/go-rendezvous)
Requires:       go(github.com/prometheus/client_golang)
Requires:       go(go.opentelemetry.io/auto/sdk)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/attribute)
Requires:       go(go.opentelemetry.io/otel/codes)
Requires:       go(go.opentelemetry.io/otel/metric)
Requires:       go(go.opentelemetry.io/otel/semconv/v1.12.0)
Requires:       go(go.opentelemetry.io/otel/trace)

%description
go-redis v9 is a type-safe Redis client for Go, consolidated with its
extra/rediscmd, extra/redisotel, and extra/redisprometheus submodules.

%prep -a
# Drop non-product example demos, doctests, and customvet static analyzer tooling.
rm -rf example doctests internal/customvet
# Expose /v9 subdirectories under extra/* from the main v9.7.3 source archive.
install -d extra/rediscmd/v9 extra/redisotel/v9 extra/redisprometheus/v9
find extra/rediscmd -maxdepth 1 -mindepth 1 -not -name v9 -exec mv {} extra/rediscmd/v9/ \;
find extra/redisotel -maxdepth 1 -mindepth 1 -not -name v9 -exec mv {} extra/redisotel/v9/ \;
find extra/redisprometheus -maxdepth 1 -mindepth 1 -not -name v9 -exec mv {} extra/redisprometheus/v9/ \;

%install -a
# Place extra/* submodules at github.com/redis/go-redis/extra alongside the /v9 root module.
mv %{buildroot}%{go_sys_gopath}/%{go_import_path}/extra \
    %{buildroot}%{go_sys_gopath}/github.com/redis/go-redis/extra

%check -p
# Expose extra/rediscmd/v9 alongside /v9 under github.com/redis/go-redis for %check.
install -d %{_builddir}/go/src/github.com/redis/go-redis
ln -snf %{_builddir}/go/src/%{go_import_path}/extra %{_builddir}/go/src/github.com/redis/go-redis/extra

%files
%doc CHANGELOG.md CONTRIBUTING.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}
%{go_sys_gopath}/github.com/redis/go-redis/extra

%changelog
%autochangelog
