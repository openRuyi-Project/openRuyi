# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           perfsprint
%define go_import_path  github.com/catenacyber/perfsprint

Name:           perfsprint
Version:        0.10.1
Release:        %autorelease
Summary:        Find simpler Go formatting operations
License:        MIT
URL:            https://github.com/catenacyber/perfsprint
#!RemoteAsset:  sha256:d3fc6bcd689081fad06004ed956048720afd15790103763ee25c4c8823928f41
Source0:        https://github.com/catenacyber/perfsprint/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)

# The analyzer invokes go through x/tools to load target packages.
Requires:       go

%description
perfsprint suggests faster alternatives to formatting and string
concatenation operations in Go source.

%package     -n go-github-catenacyber-perfsprint
Summary:        Go source for perfsprint
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-catenacyber-perfsprint
This package contains the complete perfsprint library, command and test sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/perfsprint .

%install
install -D -m 0755 %{_builddir}/perfsprint %{buildroot}%{_bindir}/perfsprint
%buildsystem_golangmodules_install

%check -a
# Exercise the installed command with accepted and rejected input offline.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/perfsprint-smoke/good %{_builddir}/perfsprint-smoke/bad
cd %{_builddir}/perfsprint-smoke
cat > go.mod <<'EOF'
module example.org/perfsprint-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
import "strconv"
func show(value int) string { return strconv.Itoa(value) }
EOF
cat > bad/sample.go <<'EOF'
package smoke
import "fmt"
func show(value int) string { return fmt.Sprintf("%d",value) }
EOF
%{buildroot}%{_bindir}/perfsprint ./good
if %{buildroot}%{_bindir}/perfsprint ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F 'strconv.Itoa' diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/perfsprint ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/perfsprint ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'strconv.Itoa' diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/perfsprint

%files -n go-github-catenacyber-perfsprint
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
