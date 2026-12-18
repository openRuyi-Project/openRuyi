# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           contextcheck
%define go_import_path  github.com/kkHAIKE/contextcheck

Name:           contextcheck
Version:        1.1.6
Release:        %autorelease
Summary:        Check Go context propagation
License:        Apache-2.0
URL:            https://github.com/kkHAIKE/contextcheck
#!RemoteAsset:  sha256:4a3ffda677d1fb67b39b33688607e6a3bfb31a5fb393ee1ba7a0ed74f9b71a1a
Source0:        https://github.com/kkHAIKE/contextcheck/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/gostaticanalysis/analysisutil)
BuildRequires:  go(golang.org/x/tools)

# The command invokes go to inspect modules or analyze target packages.
Requires:       go

%description
contextcheck detects calls that discard or fail to propagate an inherited
context. It supports standalone and go vet analysis.

%package     -n go-github-kkhaike-contextcheck
Summary:        Go source for contextcheck
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/gostaticanalysis/analysisutil)
Requires:       go(golang.org/x/tools)

%description -n go-github-kkhaike-contextcheck
This package contains the complete contextcheck library, command and test sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/contextcheck ./cmd/contextcheck

%install
install -D -m 0755 %{_builddir}/contextcheck %{buildroot}%{_bindir}/contextcheck
%buildsystem_golangmodules_install

%check -a
# Exercise the installed command with accepted and rejected input offline.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/contextcheck-smoke/good %{_builddir}/contextcheck-smoke/bad
cd %{_builddir}/contextcheck-smoke
cat > go.mod <<'EOF'
module example.org/contextcheck-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
import "context"
func sink(ctx context.Context) { _ = ctx.Err() }
func call(ctx context.Context) { sink(ctx) }
EOF
cat > bad/sample.go <<'EOF'
package smoke
import "context"
func sink(ctx context.Context) { _ = ctx.Err() }
func call(ctx context.Context) { sink(context.Background()) }
EOF
%{buildroot}%{_bindir}/contextcheck ./good
if %{buildroot}%{_bindir}/contextcheck ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F 'Non-inherited new context' diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/contextcheck ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/contextcheck ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'Non-inherited new context' diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/contextcheck

%files -n go-github-kkhaike-contextcheck
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
