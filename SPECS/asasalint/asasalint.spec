# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           asasalint
%define go_import_path  github.com/alingse/asasalint

Name:           asasalint
Version:        0.0.11
Release:        %autorelease
Summary:        Check variadic arguments in Go calls
License:        MIT
URL:            https://github.com/alingse/asasalint
#!RemoteAsset:  sha256:cf706c488ea314102d197f42c2efeadf8838a0ecd8ff45e4d06d2e45f5f85d67
Source0:        https://github.com/alingse/asasalint/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

# Retain the compatibility fix from the existing source-package proposal.
Patch2000:      2000-support-go-types-aliases.patch
# Retain the compatibility fix from the existing source-package proposal.
Patch2001:      2001-resolve-slice-element-aliases.patch

BuildRequires:  go >= 1.22
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)

# The analyzer invokes go through x/tools to load target packages.
Requires:       go

%description
asasalint detects slices passed as single interface values where expansion
into a variadic argument list was intended.

%package     -n go-github-alingse-asasalint
Summary:        Go source for asasalint
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-alingse-asasalint
This package contains the complete asasalint library, command and test sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/asasalint ./cmd/asasalint

%install
install -D -m 0755 %{_builddir}/asasalint %{buildroot}%{_bindir}/asasalint
%buildsystem_golangmodules_install

%check -a
# Exercise the installed command with accepted and rejected input offline.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/asasalint-smoke/good %{_builddir}/asasalint-smoke/bad
cd %{_builddir}/asasalint-smoke
cat > go.mod <<'EOF'
module example.org/asasalint-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
func sink(args ...any) int { return len(args) }; func call(args ...any) int { return sink(args...) }
EOF
cat > bad/sample.go <<'EOF'
package smoke
func sink(args ...any) int { return len(args) }; func call(args ...any) int { return sink(args) }
EOF
%{buildroot}%{_bindir}/asasalint ./good
if %{buildroot}%{_bindir}/asasalint ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F 'pass []any as any' diagnostics
# Upstream parses its own flags before singlechecker; use its standalone CLI.

%files
%doc README.md
%license LICENSE
%{_bindir}/asasalint

%files -n go-github-alingse-asasalint
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
