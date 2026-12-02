# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           rowserrcheck
%define go_import_path  github.com/golangci/rowserrcheck
%define commit_id       c5f79b8a11bad3c277b94e77fc3aebf289ec0a8b

Name:           rowserrcheck
Version:        0+git20261202.c5f79b8a11ba
Release:        %autorelease
Summary:        Check error handling after SQL row iteration in Go
License:        MIT
URL:            https://github.com/golangci/rowserrcheck
#!RemoteAsset:  sha256:f8c4b86d9c9f7eba09c3ed4572401c39d0e5d6f2762d35422fabd3f627ca2643
Source0:        https://github.com/golangci/rowserrcheck/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)

# The analysis driver invokes go to load and type-check target packages.
Requires:       go

%description
rowserrcheck analyzes Go programs for missing sql.Rows.Err checks
after row iteration. It also exposes a reusable Go analysis pass.

%package     -n go-github-golangci-rowserrcheck
Summary:        Go source for rowserrcheck
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-golangci-rowserrcheck
This package contains the complete rowserrcheck analyzer and command sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/rowserrcheck .

%install
install -D -m 0755 %{_builddir}/rowserrcheck %{buildroot}%{_bindir}/rowserrcheck
%buildsystem_golangmodules_install

%check -a
# Validate both command-line and go vet operation on an offline module.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/rowserrcheck-smoke/good %{_builddir}/rowserrcheck-smoke/bad
cd %{_builddir}/rowserrcheck-smoke
cat > go.mod <<'EOF'
module example.org/rowserrcheck-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
import "database/sql"
func scan(db *sql.DB) error {
 rows, err := db.Query("select 1")
 if err != nil { return err }
 defer rows.Close()
 for rows.Next() {}
 return rows.Err()
}
EOF
cat > bad/sample.go <<'EOF'
package smoke
import "database/sql"
func scan(db *sql.DB) error {
 rows, err := db.Query("select 1")
 if err != nil { return err }
 defer rows.Close()
 for rows.Next() {}
 return nil
}
EOF
%{buildroot}%{_bindir}/rowserrcheck ./good
if %{buildroot}%{_bindir}/rowserrcheck ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F "rows.Err must be checked" diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/rowserrcheck ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/rowserrcheck ./bad > vet-diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F "rows.Err must be checked" vet-diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/rowserrcheck

%files -n go-github-golangci-rowserrcheck
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
