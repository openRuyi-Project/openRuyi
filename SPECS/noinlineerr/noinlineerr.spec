# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           noinlineerr
%define go_import_path  github.com/AlwxSin/noinlineerr

Name:           noinlineerr
Version:        1.0.6
Release:        %autorelease
Summary:        Check inline Go error handling
License:        MIT
URL:            https://github.com/AlwxSin/noinlineerr
#!RemoteAsset:  sha256:32cfdfea0fb14cf516b4f134ec8c99b2d91b6d204b95371fbe7e55bc3693e77a
Source0:        https://github.com/AlwxSin/noinlineerr/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

# Retain the compatibility fix from the existing source-package proposal.
Patch2000:      2000-use-diagnostic-for-dynamic-message.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)

# The analyzer invokes go through x/tools to load target packages.
Requires:       go

%description
noinlineerr detects error assignments embedded in if statements and offers
fixes that move the assignment before the condition.

%package     -n go-github-alwxsin-noinlineerr
Summary:        Go source for noinlineerr
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-alwxsin-noinlineerr
This package contains the complete noinlineerr library, command and test sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/noinlineerr ./cmd/noinlineerr

%install
install -D -m 0755 %{_builddir}/noinlineerr %{buildroot}%{_bindir}/noinlineerr
%buildsystem_golangmodules_install

%check -a
# Exercise the installed command with accepted and rejected input offline.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/noinlineerr-smoke/good %{_builddir}/noinlineerr-smoke/bad
cd %{_builddir}/noinlineerr-smoke
cat > go.mod <<'EOF'
module example.org/noinlineerr-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
func run(f func() error) error { err := f(); if err != nil { return err }; return nil }
EOF
cat > bad/sample.go <<'EOF'
package smoke
func run(f func() error) error { if err := f(); err != nil { return err }; return nil }
EOF
%{buildroot}%{_bindir}/noinlineerr ./good
if %{buildroot}%{_bindir}/noinlineerr ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F 'avoid inline error handling' diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/noinlineerr ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/noinlineerr ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'avoid inline error handling' diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/noinlineerr

%files -n go-github-alwxsin-noinlineerr
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
