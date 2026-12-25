# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           iota-mixing
%define go_import_path  github.com/AdminBenni/iota-mixing

Name:           iota-mixing
Version:        1.0.0
Release:        %autorelease
Summary:        Find mixed iota and unrelated constant declarations in Go
License:        MIT
URL:            https://github.com/AdminBenni/iota-mixing
#!RemoteAsset:  sha256:f2869f9b4b1b70c2b34649e8bfd89824d0c2395a5946f3b9249cd03349751235
Source0:        https://github.com/AdminBenni/iota-mixing/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)

# The analysis driver invokes go to load and type-check target packages.
Requires:       go

%description
iota-mixing checks for unrelated constants in blocks that use iota.
It helps avoid unintended enumeration values and exposes a Go analyzer.

%package     -n go-github-adminbenni-iota-mixing
Summary:        Go source for iota-mixing
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-adminbenni-iota-mixing
This package contains the complete iota-mixing analyzer and command sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/iota-mixing ./cmd/iota-mixing

%install
install -D -m 0755 %{_builddir}/iota-mixing %{buildroot}%{_bindir}/iota-mixing
%buildsystem_golangmodules_install

%check -a
# Validate both command-line and go vet operation on an offline module.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/iota-mixing-smoke/good %{_builddir}/iota-mixing-smoke/bad
cd %{_builddir}/iota-mixing-smoke
cat > go.mod <<'EOF'
module example.org/iota-mixing-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
const Label = "value"
const (
 First = iota
 Second
)
EOF
cat > bad/sample.go <<'EOF'
package smoke
const (
 Label = "value"
 First = iota
 Second
)
EOF
%{buildroot}%{_bindir}/iota-mixing ./good
if %{buildroot}%{_bindir}/iota-mixing ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F "iota mixing. keep iotas in separate blocks" diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/iota-mixing ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/iota-mixing ./bad > vet-diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F "iota mixing. keep iotas in separate blocks" vet-diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/iota-mixing

%files -n go-github-adminbenni-iota-mixing
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
