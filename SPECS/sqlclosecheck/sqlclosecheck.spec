# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           sqlclosecheck
%define go_import_path  github.com/ryanrolds/sqlclosecheck

Name:           sqlclosecheck
Version:        0.6.0
Release:        %autorelease
Summary:        Check that Go SQL rows and statements are closed
License:        MIT
URL:            https://github.com/ryanrolds/sqlclosecheck
#!RemoteAsset:  sha256:3520a1c62e1667b67d0a4a3be07224a669bf906b175b2e172d01f15b377b2faa
Source0:        https://github.com/ryanrolds/sqlclosecheck/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)
# Upstream command-level fixtures exercise these database libraries.
BuildRequires:  go(github.com/go-sql-driver/mysql)
BuildRequires:  go(github.com/jackc/pgx/v5)
BuildRequires:  go(github.com/jmoiron/sqlx)

# The analysis driver invokes go to load and type-check target packages.
Requires:       go

%description
sqlclosecheck analyzes Go programs for SQL rows and statements that are not
closed or whose Close calls are not deferred. It supports standalone and
go vet analysis.

%package     -n go-github-ryanrolds-sqlclosecheck
Summary:        Go source for sqlclosecheck
# Includes the upstream vendored sources used by analyzer test fixtures.
License:        MIT AND BSD-3-Clause
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-ryanrolds-sqlclosecheck
This package contains the complete sqlclosecheck analyzer and command sources.

%prep -a
# Unbundle both copies created by go_prep; retain nested test fixture sources.
rm -rf vendor %{_builddir}/go/src/%{go_import_path}/vendor
mkdir fixture-licenses
find pkg/analyzer/testdata/vendor -type f -name LICENSE \
    -exec cp --parents -t fixture-licenses '{}' +

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/sqlclosecheck .

%install
install -D -m 0755 %{_builddir}/sqlclosecheck %{buildroot}%{_bindir}/sqlclosecheck
%buildsystem_golangmodules_install

%check -a
export GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
# Retain the Makefile's command-level SQLX and PGX expected diagnostics.
for fixture in sqlx_examples pgx_examples; do
    if %__go vet -vettool=%{buildroot}%{_bindir}/sqlclosecheck ./testdata/$fixture > %{_builddir}/$fixture-results.txt 2>&1; then
        exit 1
    else
        test "$?" = 1
    fi
    # Current go vet omits the package banner; retain every expected diagnostic.
    sed '\|^# %{go_import_path}/testdata/'"$fixture"'$|d' \
        testdata/$fixture/expected_results.txt > %{_builddir}/$fixture-expected.txt
    diff -u %{_builddir}/$fixture-expected.txt %{_builddir}/$fixture-results.txt
done

# Validate the installed command with positive and negative standard-library cases.
export GO111MODULE=on
mkdir -p %{_builddir}/sqlclosecheck-smoke/good %{_builddir}/sqlclosecheck-smoke/bad
cd %{_builddir}/sqlclosecheck-smoke
cat > go.mod <<'EOF'
module example.org/sqlclosecheck-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
import "database/sql"
func query(db *sql.DB) error {
 rows, err := db.Query("select 1")
 if err != nil { return err }
 defer rows.Close()
 return nil
}
EOF
cat > bad/sample.go <<'EOF'
package smoke
import "database/sql"
func query(db *sql.DB) error {
 rows, err := db.Query("select 1")
 if err != nil { return err }
 rows.Close()
 return nil
}
EOF
%{buildroot}%{_bindir}/sqlclosecheck ./good
if %{buildroot}%{_bindir}/sqlclosecheck ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F 'Close should use defer' diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/sqlclosecheck ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/sqlclosecheck ./bad > vet-diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'Close should use defer' vet-diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/sqlclosecheck

%files -n go-github-ryanrolds-sqlclosecheck
%doc README.md
%license LICENSE fixture-licenses
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
