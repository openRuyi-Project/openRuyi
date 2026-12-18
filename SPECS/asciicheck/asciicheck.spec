# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           asciicheck
%define go_import_path  github.com/golangci/asciicheck

Name:           asciicheck
Version:        0.5.0
Release:        %autorelease
Summary:        Check Go identifiers for non-ASCII characters
License:        MIT
URL:            https://github.com/golangci/asciicheck
#!RemoteAsset:  sha256:d8be3bdd9439c2f629463df0356464c9c7dd4f8951656bce1c7d507748b45218
Source0:        https://github.com/golangci/asciicheck/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)

# The analysis driver invokes go to load and type-check target packages.
Requires:       go

%description
asciicheck detects non-ASCII identifiers in Go source code. It can run
as a standalone analyzer or as a go vet analysis tool.

%package     -n go-github-golangci-asciicheck
Summary:        Go source for asciicheck
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-golangci-asciicheck
This package contains the complete asciicheck analyzer and command sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/asciicheck ./cmd/asciicheck

%install
install -D -m 0755 %{_builddir}/asciicheck %{buildroot}%{_bindir}/asciicheck
%buildsystem_golangmodules_install

%check -a
# Validate both command-line and go vet operation on an offline module.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/asciicheck-smoke/good %{_builddir}/asciicheck-smoke/bad
cd %{_builddir}/asciicheck-smoke
cat > go.mod <<'EOF'
module example.org/asciicheck-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
var Cafe int
EOF
cat > bad/sample.go <<'EOF'
package smoke
var Café int
EOF
%{buildroot}%{_bindir}/asciicheck ./good
if %{buildroot}%{_bindir}/asciicheck ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F "contain non-ASCII character" diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/asciicheck ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/asciicheck ./bad > vet-diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F "contain non-ASCII character" vet-diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/asciicheck

%files -n go-github-golangci-asciicheck
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
