# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           testifylint
%define go_import_path  github.com/Antonboom/testifylint

Name:           testifylint
Version:        1.6.4
Release:        %autorelease
Summary:        Check Go testify assertions for common mistakes
License:        MIT
URL:            https://github.com/Antonboom/testifylint
#!RemoteAsset:  sha256:d673d97771baaa406831f692181963ec682497f77c2dcdab6fdec89d8b4389ca
Source0:        https://github.com/Antonboom/testifylint/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

# Current x/tools removes imports made unused by suggested fixes.
Patch2000:      2000-match-suggested-fix-import-cleanup.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(github.com/stretchr/testify)

# The analysis driver invokes go to load and type-check target packages.
Requires:       go

%description
testifylint detects mistakes in testify assertions and suggests clearer
assertion helpers. It supports standalone and go vet analysis.

%package     -n go-github-antonboom-testifylint
Summary:        Go source for testifylint
# Includes the upstream vendored sources used by analyzer test fixtures.
License:        MIT AND Apache-2.0 AND BSD-3-Clause AND ISC
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-antonboom-testifylint
This package contains the complete testifylint analyzer and command sources.

%prep -a
# Keep fixture licenses under their upstream paths to avoid basename collisions.
mkdir fixture-licenses
find analyzer/testdata/src/vendor -type f \( -iname 'license*' -o -iname 'notice*' \) \
    -exec cp --parents -t fixture-licenses '{}' +

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -ldflags="-X main.version=%{version}" -o %{_builddir}/testifylint .

%install
install -D -m 0755 %{_builddir}/testifylint %{buildroot}%{_bindir}/testifylint
%buildsystem_golangmodules_install

%check -a
# Validate the installed standalone command and go vet driver offline.
export GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
export GO111MODULE=off
export GOPATH="%{_builddir}/testifylint-smoke:%{gopath}"
mkdir -p %{_builddir}/testifylint-smoke/src/fixture/good %{_builddir}/testifylint-smoke/src/fixture/bad
cd %{_builddir}/testifylint-smoke/src/fixture
cat > good/sample_test.go <<'EOF'
package smoke
import (
 "testing"
 "github.com/stretchr/testify/assert"
)
func TestExample(t *testing.T) {
 result := true
 assert.True(t, result)
}
EOF
cat > bad/sample_test.go <<'EOF'
package smoke
import (
 "testing"
 "github.com/stretchr/testify/assert"
)
func TestExample(t *testing.T) {
 result := true
 assert.Equal(t, true, result)
}
EOF
%{buildroot}%{_bindir}/testifylint -disable-all -enable=bool-compare ./good
if %{buildroot}%{_bindir}/testifylint -disable-all -enable=bool-compare ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F 'bool-compare: use assert.True' diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/testifylint -disable-all -enable=bool-compare ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/testifylint -disable-all -enable=bool-compare ./bad > vet-diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'bool-compare: use assert.True' vet-diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/testifylint

%files -n go-github-antonboom-testifylint
%doc README.md
%license LICENSE fixture-licenses
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
