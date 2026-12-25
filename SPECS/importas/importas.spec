# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           importas
%define go_import_path  github.com/julz/importas

Name:           importas
Version:        0.2.0
Release:        %autorelease
Summary:        Enforce consistent Go import aliases
License:        Apache-2.0
URL:            https://github.com/julz/importas
#!RemoteAsset:  sha256:285d5b78d6294f44c199cc6afab22d69ef20107b2d58ce2f556a144f27be54b9
Source0:        https://github.com/julz/importas/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

# Preserve every alias and suggested-fix test with local, offline fixtures.
Patch2000:      2000-use-self-contained-alias-fixtures.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)

# The analysis driver invokes go to load and type-check target packages.
Requires:       go

%description
importas checks configured import aliases and suggests fixes for mismatched,
missing or unnecessary aliases. It supports standalone and go vet analysis.

%package     -n go-github-julz-importas
Summary:        Go source for importas
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-julz-importas
This package contains the complete importas analyzer and command sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/importas ./cmd/importas

%install
install -D -m 0755 %{_builddir}/importas %{buildroot}%{_bindir}/importas
%buildsystem_golangmodules_install

%check -a
# Validate the installed standalone command and go vet driver offline.
export GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
export GO111MODULE=on
mkdir -p %{_builddir}/importas-smoke/good %{_builddir}/importas-smoke/bad
cd %{_builddir}/importas-smoke
cat > go.mod <<'EOF'
module example.org/importas-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
import format "fmt"
func print() { format.Println("example") }
EOF
cat > bad/sample.go <<'EOF'
package smoke
import f "fmt"
func print() { f.Println("example") }
EOF
%{buildroot}%{_bindir}/importas -alias=fmt:format ./good
if %{buildroot}%{_bindir}/importas -alias=fmt:format ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F 'must be "format" according to config' diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/importas -alias=fmt:format ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/importas -alias=fmt:format ./bad > vet-diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'must be "format" according to config' vet-diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/importas

%files -n go-github-julz-importas
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
