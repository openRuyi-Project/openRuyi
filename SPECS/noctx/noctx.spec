# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           noctx
%define go_import_path  github.com/sonatard/noctx

Name:           noctx
Version:        0.5.1
Release:        %autorelease
Summary:        Find Go calls without context support
License:        MIT
URL:            https://github.com/sonatard/noctx
#!RemoteAsset:  sha256:3ad2658b76baab0e6406fdde8cce5f6a4d8ec76f66aa3e33a70f1a2532f324d9
Source0:        https://github.com/sonatard/noctx/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/gostaticanalysis/analysisutil)
BuildRequires:  go(golang.org/x/tools)

# The command invokes go to inspect modules or analyze target packages.
Requires:       go

%description
noctx detects calls that can be replaced with context-aware variants.
Its command integrates with go vet.

%package     -n go-github-sonatard-noctx
Summary:        Go source for noctx
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/gostaticanalysis/analysisutil)
Requires:       go(golang.org/x/tools)

%description -n go-github-sonatard-noctx
This package contains the complete noctx library, command and test sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/noctx ./cmd/noctx

%install
install -D -m 0755 %{_builddir}/noctx %{buildroot}%{_bindir}/noctx
%buildsystem_golangmodules_install

%check -a
# Exercise the installed command with accepted and rejected input offline.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/noctx-smoke/good %{_builddir}/noctx-smoke/bad
cd %{_builddir}/noctx-smoke
cat > go.mod <<'EOF'
module example.org/noctx-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
import ("context"; "net/http")
func request(ctx context.Context) { _, _ = http.NewRequestWithContext(ctx, "GET", "http://example.org", nil) }
EOF
cat > bad/sample.go <<'EOF'
package smoke
import "net/http"
func request() { _, _ = http.NewRequest("GET", "http://example.org", nil) }
EOF
%__go vet -vettool=%{buildroot}%{_bindir}/noctx ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/noctx ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'net/http.NewRequest must not be called' diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/noctx

%files -n go-github-sonatard-noctx
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
