# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gomoddirectives
%define go_import_path  github.com/ldez/gomoddirectives

Name:           gomoddirectives
Version:        0.10.0
Release:        %autorelease
Summary:        Check directives in Go module files
License:        Apache-2.0
URL:            https://github.com/ldez/gomoddirectives
#!RemoteAsset:  sha256:ea9f21848d575adfb6f9f57f44e40f759f095ab60d349c04b05d5f04410179f9
Source0:        https://github.com/ldez/gomoddirectives/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

# Keep module discovery enabled inside the tests that invoke go env.
Patch2000:      2000-enable-module-discovery-in-tests.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/ldez/grignotin)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(golang.org/x/tools)

# The command invokes go to inspect modules or analyze target packages.
Requires:       go

%description
gomoddirectives checks replacement, retraction, toolchain and other
directives in Go module files against configurable policies.

%package     -n go-github-ldez-gomoddirectives
Summary:        Go source for gomoddirectives
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/ldez/grignotin)
Requires:       go(golang.org/x/mod)
Requires:       go(golang.org/x/tools)

%description -n go-github-ldez-gomoddirectives
This package contains the complete gomoddirectives library, command and test sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/gomoddirectives ./cmd/gomoddirectives

%install
install -D -m 0755 %{_builddir}/gomoddirectives %{buildroot}%{_bindir}/gomoddirectives
%buildsystem_golangmodules_install

%check -a
# Exercise the installed command with accepted and rejected input offline.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/gomoddirectives-smoke/good %{_builddir}/gomoddirectives-smoke/bad
cd %{_builddir}/gomoddirectives-smoke
cat > go.mod <<'EOF'
module example.org/gomoddirectives-smoke

go 1.25
EOF
%{buildroot}%{_bindir}/gomoddirectives
cat >> go.mod <<'EOF'
replace example.org/dependency => ./local
EOF
if %{buildroot}%{_bindir}/gomoddirectives > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'replacement' diagnostics

%files
%doc readme.md
%license LICENSE
%{_bindir}/gomoddirectives

%files -n go-github-ldez-gomoddirectives
%doc readme.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
