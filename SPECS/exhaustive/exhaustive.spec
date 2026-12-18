# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           exhaustive
%define go_import_path  github.com/nishanths/exhaustive

Name:           exhaustive
Version:        0.13.0
Release:        %autorelease
Summary:        Check exhaustive Go enum switches
License:        BSD-2-Clause
URL:            https://github.com/nishanths/exhaustive
#!RemoteAsset:  sha256:062ba34f1a33f69d8cffee0f2b8da750eec3bfa912f1e2ec2eefd6bd101861f2
Source0:        https://github.com/nishanths/exhaustive/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

# https://github.com/nishanths/exhaustive/pull/89 (keeps the v0.13 API).
Patch2000:      2000-encode-analysis-facts-deterministically.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)

# The command invokes go to inspect modules or analyze target packages.
Requires:       go

%description
exhaustive checks switch statements and map literals for missing enum
values. It supports standalone and go vet analysis.

%package     -n go-github-nishanths-exhaustive
Summary:        Go source for exhaustive
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-nishanths-exhaustive
This package contains the complete exhaustive library, command and test sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/exhaustive ./cmd/exhaustive

%install
install -D -m 0755 %{_builddir}/exhaustive %{buildroot}%{_bindir}/exhaustive
%buildsystem_golangmodules_install

%check -a
# Exercise the installed command with accepted and rejected input offline.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/exhaustive-smoke/good %{_builddir}/exhaustive-smoke/bad
cd %{_builddir}/exhaustive-smoke
cat > go.mod <<'EOF'
module example.org/exhaustive-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
type Color int
const (Red Color = iota; Blue)
func check(c Color) { switch c { case Red: case Blue: } }
EOF
cat > bad/sample.go <<'EOF'
package smoke
type Color int
const (Red Color = iota; Blue)
func check(c Color) { switch c { case Red: } }
EOF
%{buildroot}%{_bindir}/exhaustive ./good
if %{buildroot}%{_bindir}/exhaustive ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F 'missing cases in switch' diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/exhaustive ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/exhaustive ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'missing cases in switch' diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/exhaustive

%files -n go-github-nishanths-exhaustive
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
