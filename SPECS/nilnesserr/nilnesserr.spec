# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           nilnesserr
%define go_import_path  github.com/alingse/nilnesserr

Name:           nilnesserr
Version:        0.2.0
Release:        %autorelease
Summary:        Detect nil errors returned after error checks
License:        MIT AND BSD-3-Clause
URL:            https://github.com/alingse/nilnesserr
#!RemoteAsset:  sha256:06529af0a9bc6bbf859c11026add9f6570f38791a6e75abf1a22beadd3e74fbd
Source0:        https://github.com/alingse/nilnesserr/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
# The embedded nilness and type-parameter code retains the Go Authors' license.
#!RemoteAsset:  sha256:911f8f5782931320f5b8d1160a76365b83aea6447ee6c04fa6d5591467db9dad
Source1:        https://raw.githubusercontent.com/golang/tools/v0.28.0/LICENSE#/LICENSE.golang
# License for the nilerr code adapted in nilerr.go.
#!RemoteAsset:  sha256:07ed8cb7a00d09e465c6ba8f16480cf9d41ee263b26b30e12a4f91bb9818ccb1
Source2:        https://raw.githubusercontent.com/gostaticanalysis/nilerr/v0.1.2/LICENSE#/LICENSE.nilerr
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)

# The analyzer invokes go through x/tools to load target packages.
Requires:       go

%description
nilnesserr uses static single-assignment analysis to find nil error values
returned or wrapped after a different error was found to be non-nil.

%package     -n go-github-alingse-nilnesserr
Summary:        Go source for nilnesserr
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-alingse-nilnesserr
This package contains the complete nilnesserr library, command and test sources.

%prep -a
cp %{SOURCE1} LICENSE.golang
cp %{SOURCE2} LICENSE.nilerr

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/nilnesserr ./cmd/nilnesserr

%install
install -D -m 0755 %{_builddir}/nilnesserr %{buildroot}%{_bindir}/nilnesserr
%buildsystem_golangmodules_install

%check -a
# Exercise the installed command with accepted and rejected input offline.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/nilnesserr-smoke/good %{_builddir}/nilnesserr-smoke/bad
cd %{_builddir}/nilnesserr-smoke
cat > go.mod <<'EOF'
module example.org/nilnesserr-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
func run(f func() error) error { err:=f(); if err!=nil { return err }; err2:=f(); if err2!=nil { return err2 }; return nil }
EOF
cat > bad/sample.go <<'EOF'
package smoke
func run(f func() error) error { err:=f(); if err!=nil { return err }; err2:=f(); if err2!=nil { return err }; return nil }
EOF
%{buildroot}%{_bindir}/nilnesserr ./good
if %{buildroot}%{_bindir}/nilnesserr ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F 'return a nil value error after check error' diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/nilnesserr ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/nilnesserr ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'return a nil value error after check error' diagnostics

%files
%doc README.md
%license LICENSE LICENSE.golang LICENSE.nilerr
%{_bindir}/nilnesserr

%files -n go-github-alingse-nilnesserr
%doc README.md
%license LICENSE LICENSE.golang LICENSE.nilerr
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
