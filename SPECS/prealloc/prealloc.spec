# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           prealloc
%define go_import_path  github.com/alexkohler/prealloc

Name:           prealloc
Version:        1.1.0
Release:        %autorelease
Summary:        Find Go slices that can be preallocated
License:        MIT
URL:            https://github.com/alexkohler/prealloc
#!RemoteAsset:  sha256:fe34c7f66b3c5e79c20a7dc751b7e2136576c624a09689514e2ebac8bd1edc21
Source0:        https://github.com/alexkohler/prealloc/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)

# The analyzer invokes go through x/tools to load target packages.
Requires:       go

%description
prealloc finds slice declarations whose capacity can be allocated before
appending values in a loop.

%package     -n go-github-alexkohler-prealloc
Summary:        Go source for prealloc
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-alexkohler-prealloc
This package contains the complete prealloc library, command and test sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/prealloc .

%install
install -D -m 0755 %{_builddir}/prealloc %{buildroot}%{_bindir}/prealloc
%buildsystem_golangmodules_install

%check -a
# Exercise the installed command with accepted and rejected input offline.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/prealloc-smoke/good %{_builddir}/prealloc-smoke/bad
cd %{_builddir}/prealloc-smoke
cat > go.mod <<'EOF'
module example.org/prealloc-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
func copyValues(values []int) []int { result := make([]int,0,len(values)); for _, v := range values { result=append(result,v) }; return result }
EOF
cat > bad/sample.go <<'EOF'
package smoke
func copyValues(values []int) []int { var result []int; for _, v := range values { result=append(result,v) }; return result }
EOF
%{buildroot}%{_bindir}/prealloc ./good
if %{buildroot}%{_bindir}/prealloc ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F 'Consider preallocating' diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/prealloc ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/prealloc ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'Consider preallocating' diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/prealloc

%files -n go-github-alexkohler-prealloc
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
