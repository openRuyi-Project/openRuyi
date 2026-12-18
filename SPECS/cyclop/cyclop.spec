# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           cyclop
%define go_import_path  github.com/bkielbasa/cyclop

Name:           cyclop
Version:        1.2.3
Release:        %autorelease
Summary:        Check Go cyclomatic complexity
License:        MIT
URL:            https://github.com/bkielbasa/cyclop
#!RemoteAsset:  sha256:53c63def874811feec2a2d1e0afbc4216fe67c1ff210618c291afa6884d2cd6f
Source0:        https://github.com/bkielbasa/cyclop/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)

# The analyzer invokes go through x/tools to load target packages.
Requires:       go

%description
cyclop reports functions and packages whose cyclomatic complexity exceeds
configurable limits.

%package     -n go-github-bkielbasa-cyclop
Summary:        Go source for cyclop
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-bkielbasa-cyclop
This package contains the complete cyclop library, command and test sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/cyclop ./cmd/cyclop

%install
install -D -m 0755 %{_builddir}/cyclop %{buildroot}%{_bindir}/cyclop
%buildsystem_golangmodules_install

%check -a
# Exercise the installed command with accepted and rejected input offline.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/cyclop-smoke/good %{_builddir}/cyclop-smoke/bad
cd %{_builddir}/cyclop-smoke
cat > go.mod <<'EOF'
module example.org/cyclop-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
func check(value int) int { return value }
EOF
cat > bad/sample.go <<'EOF'
package smoke
func check(value int) int { if value>0 { return value }; return -value }
EOF
%{buildroot}%{_bindir}/cyclop -maxComplexity=1 ./good
if %{buildroot}%{_bindir}/cyclop -maxComplexity=1 ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F 'calculated cyclomatic complexity' diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/cyclop -maxComplexity=1 ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/cyclop -maxComplexity=1 ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'calculated cyclomatic complexity' diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/cyclop

%files -n go-github-bkielbasa-cyclop
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
