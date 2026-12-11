# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-critic
%define go_import_path  github.com/go-critic/go-critic

Name:           go-critic
Version:        0.15.0
Release:        %autorelease
Summary:        Extensible diagnostics for Go source code
License:        MIT
URL:            https://github.com/go-critic/go-critic
#!RemoteAsset:  sha256:6cee82b801a849aef3adb714b7900d6df7b27213af984368be4c65db8400632e
Source0:        https://github.com/go-critic/go-critic/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
Source1:        go-critic-wrapper.sh
BuildSystem:    golang

# Keep the packaged DSL visible to isolated integration-test fixtures.
Patch2000:      2000-preserve-offline-test-dependencies.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/cristalhq/acmd)
BuildRequires:  go(github.com/go-toolsmith/astcast)
BuildRequires:  go(github.com/go-toolsmith/astcopy)
BuildRequires:  go(github.com/go-toolsmith/astequal)
BuildRequires:  go(github.com/go-toolsmith/astfmt)
BuildRequires:  go(github.com/go-toolsmith/astp)
BuildRequires:  go(github.com/go-toolsmith/pkgload)
BuildRequires:  go(github.com/go-toolsmith/strparse)
BuildRequires:  go(github.com/go-toolsmith/typep)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/quasilyte/go-ruleguard)
BuildRequires:  go(github.com/quasilyte/go-ruleguard/dsl)
BuildRequires:  go(github.com/quasilyte/regex/syntax)
BuildRequires:  go(golang.org/x/tools)

# Package loading invokes Go; dynamic rules import the installed DSL.
Requires:       go
Requires:       go(github.com/quasilyte/go-ruleguard/dsl)

%description
go-critic checks Go source for bugs, performance issues, and style
problems. It supports embedded checks and user-defined ruleguard rules.

%package     -n go-github-go-critic-go-critic
Summary:        Go source for go-critic
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/cristalhq/acmd)
Requires:       go(github.com/go-toolsmith/astcast)
Requires:       go(github.com/go-toolsmith/astcopy)
Requires:       go(github.com/go-toolsmith/astequal)
Requires:       go(github.com/go-toolsmith/astfmt)
Requires:       go(github.com/go-toolsmith/astp)
Requires:       go(github.com/go-toolsmith/pkgload)
Requires:       go(github.com/go-toolsmith/strparse)
Requires:       go(github.com/go-toolsmith/typep)
Requires:       go(github.com/quasilyte/go-ruleguard)
Requires:       go(github.com/quasilyte/go-ruleguard/dsl)
Requires:       go(github.com/quasilyte/regex/syntax)
Requires:       go(golang.org/x/tools)

%description -n go-github-go-critic-go-critic
This package contains the complete go-critic libraries and command sources.

%prep -a
# The tools module contains coverage and consistency tooling, not public APIs.
rm -rf tools

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -ldflags '-X main.Version=%{version}' -o %{_builddir}/go-critic ./cmd/go-critic

%install
install -D -m 0755 %{_builddir}/go-critic %{buildroot}%{_libexecdir}/go-critic/go-critic
install -D -m 0755 %{SOURCE1} %{buildroot}%{_bindir}/go-critic
sed -i -e 's|@LIBEXECDIR@|%{_libexecdir}|g' -e 's|@GOPATH@|%{gopath}|g' %{buildroot}%{_bindir}/go-critic
# Upstream retains gocritic as a compatibility command with identical source.
ln -s go-critic %{buildroot}%{_bindir}/gocritic
%buildsystem_golangmodules_install

%check -a
# Load an installed ruleguard DSL and diagnose a file through the launcher.
export GO111MODULE=off GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
export GOPATH=%{gopath}
mkdir -p %{_builddir}/critic-smoke
cd %{_builddir}/critic-smoke
sed 's|exec %{_libexecdir}/|exec %{buildroot}%{_libexecdir}/|' \
    %{buildroot}%{_bindir}/go-critic > go-critic
cat > rules.go <<'EOF'
//go:build ignore
package gorules
import "github.com/quasilyte/go-ruleguard/dsl"
func rejectPanic(m dsl.Matcher) {
    m.Match(`panic($x)`).Report("openRuyi rule loaded")
}
EOF
cat > input.go <<'EOF'
package smoke
func example() { panic("offline") }
EOF
if sh go-critic check -enable ruleguard -@ruleguard.rules rules.go -@ruleguard.failOn all input.go > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'openRuyi rule loaded' diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/go-critic
%{_bindir}/gocritic
%{_libexecdir}/go-critic

%files -n go-github-go-critic-go-critic
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
