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

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/jackc/pgpassfile)
Requires:       go(github.com/jackc/pgservicefile)
Requires:       go(github.com/jackc/puddle/v2)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/text)

%description
pgx provides a native PostgreSQL driver, database/sql integration, connection
pooling, protocol handling and codecs for PostgreSQL data types.

%check -p
%{go_common}
export GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/pgx-test-certs %{_builddir}/pgx-test-socket
PGX_CERT_DIR=%{_builddir}/pgx-test-certs
PGX_DATA_DIR=%{_builddir}/pgx-test-data
PGX_SOCKET_DIR=%{_builddir}/pgx-test-socket
cp testsetup/generate_certs.go "$PGX_CERT_DIR/"
(cd "$PGX_CERT_DIR" && %__go run generate_certs.go)
initdb -D "$PGX_DATA_DIR" -U postgres -A trust --no-locale --encoding=UTF8
cp testsetup/pg_hba.conf "$PGX_DATA_DIR/pg_hba.conf"
cat testsetup/postgresql_ssl.conf >> "$PGX_DATA_DIR/postgresql.conf"
cat >> "$PGX_DATA_DIR/postgresql.conf" <<EOF
listen_addresses = '127.0.0.1'
unix_socket_directories = '$PGX_SOCKET_DIR'
EOF
install -m 0644 "$PGX_CERT_DIR/ca.pem" "$PGX_DATA_DIR/root.crt"
install -m 0644 "$PGX_CERT_DIR/localhost.crt" "$PGX_DATA_DIR/server.crt"
install -m 0600 "$PGX_CERT_DIR/localhost.key" "$PGX_DATA_DIR/server.key"
pg_ctl -D "$PGX_DATA_DIR" -l %{_builddir}/pgx-postgresql.log -w start
trap 'pg_ctl -D "$PGX_DATA_DIR" -m immediate -w stop' EXIT
createdb -h "$PGX_SOCKET_DIR" -U postgres pgx_test
psql -h "$PGX_SOCKET_DIR" -U postgres -v ON_ERROR_STOP=1 -f testsetup/postgresql_setup.sql pgx_test
export PGX_TEST_DATABASE="host=127.0.0.1 user=pgx_md5 password=secret dbname=pgx_test"
export PGX_TEST_UNIX_SOCKET_CONN_STRING="host=$PGX_SOCKET_DIR dbname=pgx_test"
export PGX_TEST_TCP_CONN_STRING="$PGX_TEST_DATABASE"
export PGX_TEST_MD5_PASSWORD_CONN_STRING="$PGX_TEST_DATABASE"
export PGX_TEST_SCRAM_PASSWORD_CONN_STRING="host=127.0.0.1 user=pgx_scram password=secret dbname=pgx_test"
export PGX_TEST_PLAIN_PASSWORD_CONN_STRING="host=127.0.0.1 user=pgx_pw password=secret dbname=pgx_test"
export PGX_TEST_TLS_CONN_STRING="host=localhost user=pgx_ssl password=secret sslmode=verify-full sslrootcert=$PGX_CERT_DIR/ca.pem dbname=pgx_test"
export PGX_SSL_PASSWORD=certpw
export PGX_TEST_TLS_CLIENT_CONN_STRING="host=localhost user=pgx_sslcert sslmode=verify-full sslrootcert=$PGX_CERT_DIR/ca.pem sslcert=$PGX_CERT_DIR/pgx_sslcert.crt sslkey=$PGX_CERT_DIR/pgx_sslcert.key dbname=pgx_test"

%check -a
pg_ctl -D "$PGX_DATA_DIR" -m fast -w stop
trap - EXIT

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
