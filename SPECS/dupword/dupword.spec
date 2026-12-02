# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           dupword
%define go_import_path  github.com/Abirdcfly/dupword

Name:           dupword
Version:        0.1.8
Release:        %autorelease
Summary:        Find duplicate words in Go sources
License:        MIT
URL:            https://github.com/Abirdcfly/dupword
#!RemoteAsset:  sha256:40cda1220f4e34194ec16127d8e8e7885d03514ffaf41b728eb3f12ca820e4f8
Source0:        https://github.com/Abirdcfly/dupword/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)

# The analyzer invokes go through x/tools to load target packages.
Requires:       go

%description
dupword detects repeated words in Go comments and string literals.

%package     -n go-github-abirdcfly-dupword
Summary:        Go source for dupword
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-abirdcfly-dupword
This package contains the complete dupword library, command and test sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -ldflags "-X main.version=v%{version}" -o %{_builddir}/dupword ./cmd/dupword

%install
install -D -m 0755 %{_builddir}/dupword %{buildroot}%{_bindir}/dupword
%buildsystem_golangmodules_install

%check -a
# Exercise the installed command with accepted and rejected input offline.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/dupword-smoke/good %{_builddir}/dupword-smoke/bad
cd %{_builddir}/dupword-smoke
cat > go.mod <<'EOF'
module example.org/dupword-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
// This is a sentence.
const Value = 1
EOF
cat > bad/sample.go <<'EOF'
package smoke
// This is is a sentence.
const Value = 1
EOF
%{buildroot}%{_bindir}/dupword ./good
if %{buildroot}%{_bindir}/dupword ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F 'Duplicate words' diagnostics
# Upstream reserves -V for its version banner, so use the standalone driver.
%{buildroot}%{_bindir}/dupword -V > version-output
grep -F 'v%{version}' version-output

%files
%doc README.md
%license LICENSE
%{_bindir}/dupword

%files -n go-github-abirdcfly-dupword
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
