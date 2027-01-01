# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-printf-func-name
%define go_import_path  github.com/golangci/go-printf-func-name

Name:           go-printf-func-name
Version:        0.1.1
Release:        %autorelease
Summary:        Check names of printf-like Go functions
License:        MIT
URL:            https://github.com/golangci/go-printf-func-name
#!RemoteAsset:  sha256:e057d53ca11ffc956603e4cb1f07a53de096a4526aa90fc8c71d27d2f5e527f7
Source0:        https://github.com/golangci/go-printf-func-name/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)

# The analysis driver invokes go to load and type-check target packages.
Requires:       go

%description
go-printf-func-name checks that Go formatting functions use names
ending in f. It supports standalone analysis and go vet integration.

%package     -n go-github-golangci-go-printf-func-name
Summary:        Go source for go-printf-func-name
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-golangci-go-printf-func-name
This package contains the complete go-printf-func-name analyzer and command sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/go-printf-func-name ./cmd/go-printf-func-name

%install
install -D -m 0755 %{_builddir}/go-printf-func-name %{buildroot}%{_bindir}/go-printf-func-name
%buildsystem_golangmodules_install

%check -a
# Validate both command-line and go vet operation on an offline module.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/go-printf-func-name-smoke/good %{_builddir}/go-printf-func-name-smoke/bad
cd %{_builddir}/go-printf-func-name-smoke
cat > go.mod <<'EOF'
module example.org/go-printf-func-name-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
func logValuef(format string, args ...any) {}
EOF
cat > bad/sample.go <<'EOF'
package smoke
func logValue(format string, args ...any) {}
EOF
%{buildroot}%{_bindir}/go-printf-func-name ./good
if %{buildroot}%{_bindir}/go-printf-func-name ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F "should be named 'logValuef'" diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/go-printf-func-name ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/go-printf-func-name ./bad > vet-diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F "should be named 'logValuef'" vet-diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/go-printf-func-name

%files -n go-github-golangci-go-printf-func-name
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
