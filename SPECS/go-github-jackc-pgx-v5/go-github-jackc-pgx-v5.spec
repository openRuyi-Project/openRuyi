# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           pgx
%define go_import_path  github.com/jackc/pgx/v5

Name:           go-github-jackc-pgx-v5
Version:        5.5.4
Release:        %autorelease
Summary:        PostgreSQL driver and toolkit for Go
License:        MIT
URL:            https://github.com/jackc/pgx
#!RemoteAsset:  sha256:b2dfbea772a79e585f3b4ab619905beb399d363da3916e3babb46542eacbb28f
Source0:        https://github.com/jackc/pgx/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# https://github.com/jackc/pgx/commit/85b35a827aeac67cbcebd8a0262efbb8fb73ec4c
Patch1000:      1000-check-json-overflow-error-types.patch
# https://github.com/jackc/pgx/commit/f8eb0d0596742c92beb1c22e9bad95a4ecb98b09
Patch1001:      1001-handle-removed-pg19-string-mode.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/jackc/pgpassfile)
BuildRequires:  go(github.com/jackc/pgservicefile)
BuildRequires:  go(github.com/jackc/puddle/v2)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/text)
# Exercise the PostgreSQL integration tests against a private local server.
BuildRequires:  postgresql
BuildRequires:  postgresql-contrib
BuildRequires:  postgresql-server

Requires:       go(github.com/jackc/pgpassfile)
Requires:       go(github.com/jackc/pgservicefile)
Requires:       go(github.com/jackc/puddle/v2)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/text)

%description
pgx provides a native PostgreSQL driver, database/sql integration, connection
pooling, protocol handling and codecs for PostgreSQL data types.

%check -p
# The core suite needs a database. Use a private socket only and let
# upstream skip its optional TCP, authentication and TLS matrix.
pgdata=%{_builddir}/pgx-test
initdb -D "$pgdata" -U postgres -A trust --no-locale -E UTF8
pg_ctl -D "$pgdata" -l "$pgdata/server.log" -o "-h '' -k $pgdata" -w start
trap 'pg_ctl -D "$pgdata" -m fast -w stop' EXIT
psql -X -h "$pgdata" -U postgres -v ON_ERROR_STOP=1 -f testsetup/postgresql_setup.sql postgres
export PGX_TEST_DATABASE="host=$pgdata user=postgres dbname=postgres"
export PGX_TEST_UNIX_SOCKET_CONN_STRING="$PGX_TEST_DATABASE"

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
