# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           canonicalheader
%define go_import_path  github.com/golangci/canonicalheader
%define commit_id       a25c71c521f651f75aacc68e17f429df7a29a1e7

Name:           canonicalheader
Version:        0+git20261202.a25c71c521f6
Release:        %autorelease
Summary:        Check canonical HTTP header names in Go
License:        MIT
URL:            https://github.com/golangci/canonicalheader
#!RemoteAsset:  sha256:4af2e05530fe1b2b872c4fac57abcf71a552a11232a8a0c949b9ca796718f1a9
Source0:        https://github.com/golangci/canonicalheader/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/go-toolsmith/astcast)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/tools)

# The analysis driver invokes go to load and type-check target packages.
Requires:       go

%description
canonicalheader checks HTTP header names in Go programs and suggests their
canonical spelling. It supports standalone and go vet analysis.

%package     -n go-github-golangci-canonicalheader
Summary:        Go source for canonicalheader
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/go-toolsmith/astcast)
Requires:       go(golang.org/x/tools)

%description -n go-github-golangci-canonicalheader
This package contains the complete canonicalheader analyzer and command sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
# initialismer generates upstream header tables and test fixtures.
%__go build %{go_build_flags_default} -o %{_builddir}/canonicalheader ./cmd/canonicalheader

%install
install -D -m 0755 %{_builddir}/canonicalheader %{buildroot}%{_bindir}/canonicalheader
%buildsystem_golangmodules_install

%check -a
# Validate the installed standalone command and go vet driver offline.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/canonicalheader-smoke/good %{_builddir}/canonicalheader-smoke/bad
cd %{_builddir}/canonicalheader-smoke
cat > go.mod <<'EOF'
module example.org/canonicalheader-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
import "net/http"
func set(h http.Header) { h.Set("Content-Type", "text/plain") }
EOF
cat > bad/sample.go <<'EOF'
package smoke
import "net/http"
func set(h http.Header) { h.Set("content-type", "text/plain") }
EOF
%{buildroot}%{_bindir}/canonicalheader ./good
if %{buildroot}%{_bindir}/canonicalheader ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F 'use "Content-Type" instead of "content-type"' diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/canonicalheader ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/canonicalheader ./bad > vet-diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'use "Content-Type" instead of "content-type"' vet-diagnostics

%files
%doc README.md
%license LICENCE
%{_bindir}/canonicalheader

%files -n go-github-golangci-canonicalheader
%doc README.md
%license LICENCE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
