# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tparallel
%define go_import_path  github.com/moricho/tparallel

Name:           tparallel
Version:        0.3.2
Release:        %autorelease
Summary:        Check parallel Go test structure
License:        MIT
URL:            https://github.com/moricho/tparallel
#!RemoteAsset:  sha256:05c2ed831c8ce6694c4556cceaff80f100a40d180360b9c1354d69a1959a039b
Source0:        https://github.com/moricho/tparallel/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/gostaticanalysis/analysisutil)
BuildRequires:  go(golang.org/x/tools)

# The command invokes go to inspect modules or analyze target packages.
Requires:       go

%description
tparallel finds inconsistent uses of t.Parallel and cleanup in Go tests.
Its command integrates with go vet.

%package     -n go-github-moricho-tparallel
Summary:        Go source for tparallel
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/gostaticanalysis/analysisutil)
Requires:       go(golang.org/x/tools)

%description -n go-github-moricho-tparallel
This package contains the complete tparallel library, command and test sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/tparallel ./cmd/tparallel

%install
install -D -m 0755 %{_builddir}/tparallel %{buildroot}%{_bindir}/tparallel
%buildsystem_golangmodules_install

%check -a
# Exercise the installed command with accepted and rejected input offline.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/tparallel-smoke/good %{_builddir}/tparallel-smoke/bad
cd %{_builddir}/tparallel-smoke
cat > go.mod <<'EOF'
module example.org/tparallel-smoke

go 1.25
EOF
cat > good/sample_test.go <<'EOF'
package smoke
import "testing"
func TestExample(t *testing.T) { t.Parallel(); t.Run("sub", func(t *testing.T) { t.Parallel() }) }
EOF
cat > bad/sample_test.go <<'EOF'
package smoke
import "testing"
func TestExample(t *testing.T) { t.Run("sub", func(t *testing.T) { t.Parallel() }) }
EOF
%__go vet -vettool=%{buildroot}%{_bindir}/tparallel ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/tparallel ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'should call t.Parallel on the top level' diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/tparallel

%files -n go-github-moricho-tparallel
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
