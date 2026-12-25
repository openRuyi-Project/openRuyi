# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           durationcheck
%define go_import_path  github.com/charithe/durationcheck

Name:           durationcheck
Version:        0.0.11
Release:        %autorelease
Summary:        Detect multiplication of Go duration values
License:        Apache-2.0
URL:            https://github.com/charithe/durationcheck
#!RemoteAsset:  sha256:5678782dc3180edc4cd9cd136d7bc8e0ba4b547e8b9d0041319d25a716fca61c
Source0:        https://github.com/charithe/durationcheck/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)

# The command invokes go to inspect modules or analyze target packages.
Requires:       go

%description
durationcheck finds multiplication of two time.Duration values that can
produce unexpectedly long timeouts. It supports standalone and go vet analysis.

%package     -n go-github-charithe-durationcheck
Summary:        Go source for durationcheck
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-charithe-durationcheck
This package contains the complete durationcheck library, command and test sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/durationcheck ./cmd/durationcheck

%install
install -D -m 0755 %{_builddir}/durationcheck %{buildroot}%{_bindir}/durationcheck
%buildsystem_golangmodules_install

%check -a
# Exercise the installed command with accepted and rejected input offline.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/durationcheck-smoke/good %{_builddir}/durationcheck-smoke/bad
cd %{_builddir}/durationcheck-smoke
cat > go.mod <<'EOF'
module example.org/durationcheck-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
import "time"
func wait(n int) time.Duration { return time.Duration(n) * time.Second }
EOF
cat > bad/sample.go <<'EOF'
package smoke
import "time"
func wait(n time.Duration) time.Duration { return n * time.Second }
EOF
%{buildroot}%{_bindir}/durationcheck ./good
if %{buildroot}%{_bindir}/durationcheck ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F 'Multiplication of durations' diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/durationcheck ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/durationcheck ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'Multiplication of durations' diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/durationcheck

%files -n go-github-charithe-durationcheck
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
