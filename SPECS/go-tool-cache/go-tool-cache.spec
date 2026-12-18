# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-tool-cache
%define go_import_path  github.com/bradfitz/go-tool-cache
%define commit_id       c660171c910c90ddc8e1c537a843df4b049aca04

Name:           go-tool-cache
Version:        0+git20261202.c660171c910c
Release:        %autorelease
Summary:        Shared build and test caches for Go
License:        BSD-3-Clause
URL:            https://github.com/bradfitz/go-tool-cache
#!RemoteAsset:  sha256:62bf291a865485e8617990036cbdf12da18b912e5352d6112c8ba33afe388c24
Source0:        https://github.com/bradfitz/go-tool-cache/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/bradfitz/parentdeath)
BuildRequires:  go(github.com/go-jose/go-jose/v4)
BuildRequires:  go(github.com/golang-jwt/jwt/v5)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/pierrec/lz4/v4)
BuildRequires:  go(github.com/prometheus/client_golang)
BuildRequires:  go(github.com/prometheus/client_model)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(modernc.org/sqlite)

# Gateway discovery invokes ip route on Linux.
Requires:       iproute2

%description
go-tool-cache provides Go cache protocol clients and HTTP cache servers,
with local disk and SQLite-backed storage.

%package     -n go-github-bradfitz-go-tool-cache
Summary:        Go source for go-tool-cache
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/bradfitz/parentdeath)
Requires:       go(github.com/go-jose/go-jose/v4)
Requires:       go(github.com/golang-jwt/jwt/v5)
Requires:       go(github.com/pierrec/lz4/v4)
Requires:       go(github.com/prometheus/client_golang)
Requires:       go(github.com/prometheus/client_model)
Requires:       go(golang.org/x/sync)
Requires:       go(modernc.org/sqlite)

%description -n go-github-bradfitz-go-tool-cache
This package contains the complete go-tool-cache libraries and command sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/go-cacher ./cmd/go-cacher
%__go build %{go_build_flags_default} -o %{_builddir}/go-cacher-server ./cmd/go-cacher-server
%__go build %{go_build_flags_default} -o %{_builddir}/gocached ./cmd/gocached

%install
install -D -m 0755 %{_builddir}/go-cacher %{buildroot}%{_bindir}/go-cacher
install -D -m 0755 %{_builddir}/go-cacher-server %{buildroot}%{_bindir}/go-cacher-server
install -D -m 0755 %{_builddir}/gocached %{buildroot}%{_bindir}/gocached
%buildsystem_golangmodules_install

%check -a
# Run the installed GOCACHEPROG client twice and require actual cache hits.
export GO111MODULE=off GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/cache-smoke
cd %{_builddir}/cache-smoke
cat > main.go <<'EOF'
package main
func main() { println("cache smoke") }
EOF
export GOCACHE=%{_builddir}/cache-smoke/go-cache
export GOCACHEPROG="%{buildroot}%{_bindir}/go-cacher -verbose -cache-dir %{_builddir}/cache-smoke/program-cache"
%__go build -o first main.go 2> first.log
%__go build -o second main.go 2> second.log
grep -E 'closing; .*\([1-9][0-9]* hits,' second.log
cmp first second
./second 2> output
grep -Fx 'cache smoke' output
%{buildroot}%{_bindir}/go-cacher-server -help
%{buildroot}%{_bindir}/gocached -help

%files
%doc README.md
%license LICENSE
%{_bindir}/go-cacher
%{_bindir}/go-cacher-server
%{_bindir}/gocached

%files -n go-github-bradfitz-go-tool-cache
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
