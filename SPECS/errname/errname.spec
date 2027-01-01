# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           errname
%define go_import_path  github.com/Antonboom/errname

Name:           errname
Version:        1.1.2
Release:        %autorelease
Summary:        Check Go error names against naming conventions
License:        MIT
URL:            https://github.com/Antonboom/errname
#!RemoteAsset:  sha256:ec35b2bac2b77ed1b4eea1abc62a0575b0d13bf4394404f2bacb2491cda9e0ce
Source0:        https://github.com/Antonboom/errname/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)

# The analysis driver invokes go to load and type-check target packages.
Requires:       go

%description
errname checks that sentinel errors use Err prefixes and error types
use Error suffixes. It supports standalone and go vet analysis.

%package     -n go-github-antonboom-errname
Summary:        Go source for errname
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-antonboom-errname
This package contains the complete errname analyzer and command sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/errname .

%install
install -D -m 0755 %{_builddir}/errname %{buildroot}%{_bindir}/errname
%buildsystem_golangmodules_install

%check -a
# Validate both command-line and go vet operation on an offline module.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/errname-smoke/good %{_builddir}/errname-smoke/bad
cd %{_builddir}/errname-smoke
cat > go.mod <<'EOF'
module example.org/errname-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
import "errors"
var ErrMissing = errors.New("missing")
EOF
cat > bad/sample.go <<'EOF'
package smoke
import "errors"
var Missing = errors.New("missing")
EOF
%{buildroot}%{_bindir}/errname ./good
if %{buildroot}%{_bindir}/errname ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F "the sentinel error name" diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/errname ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/errname ./bad > vet-diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F "the sentinel error name" vet-diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/errname

%files -n go-github-antonboom-errname
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
