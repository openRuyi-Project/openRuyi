# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           depaware
%define go_import_path  github.com/tailscale/depaware
%define commit_id       f20f66241ec6dc75e739e08a5bfd64484d52b198

Name:           depaware
Version:        0+git20261202.f20f66241ec6
Release:        %autorelease
Summary:        Track and review Go dependency changes
License:        BSD-3-Clause
URL:            https://github.com/tailscale/depaware
#!RemoteAsset:  sha256:b9eb2d126f746a2e581bab155a02f7dbb5932488a84de899eb81821c834af48c
Source0:        https://github.com/tailscale/depaware/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

# The source dumper uses absolute paths when module metadata is unavailable.
Patch2000:      2000-test-gopath-source-paths.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/pkg/diff)
BuildRequires:  go(golang.org/x/tools)

# Package inspection and source extraction invoke the Go toolchain.
Requires:       go

%description
depaware records a Go program's dependencies across operating systems and
checks changes against a version-controlled dependency list. It can also
extract the source contributing to a compiled binary.

%package     -n go-github-tailscale-depaware
Summary:        Go source for depaware
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/pkg/diff)
Requires:       go(golang.org/x/tools)

%description -n go-github-tailscale-depaware
This package contains the complete depaware library and command sources.

%prep
%autosetup -C -p1
# This pure-Go fixture has no architecture-dependent content. Verify the
# native riscv64 result against the same fixed upstream expectation.
cp depaware/testdata/smallbin_linux_amd64.txtar depaware/testdata/smallbin_linux_riscv64.txtar
%{go_prep}

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/depaware .

%install
install -D -m 0755 %{_builddir}/depaware %{buildroot}%{_bindir}/depaware
%buildsystem_golangmodules_install

%check -a
# Exercise dependency recording and drift detection without network access.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/depaware-smoke
cd %{_builddir}/depaware-smoke
cat > go.mod <<'EOF'
module example.org/depaware-smoke

go 1.26
EOF
cat > main.go <<'EOF'
package main
import "fmt"
func main() { fmt.Println("offline") }
EOF
%{buildroot}%{_bindir}/depaware -update .
%{buildroot}%{_bindir}/depaware -check .
grep -E '[[:space:]]fmt[[:space:]]' depaware.txt
printf 'stale dependency list\n' > depaware.txt
if %{buildroot}%{_bindir}/depaware -check . > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'out of date' diagnostics

%files
%doc README.md AUTHORS
%license LICENSE
%{_bindir}/depaware

%files -n go-github-tailscale-depaware
%doc README.md AUTHORS
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
