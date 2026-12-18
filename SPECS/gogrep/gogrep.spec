# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gogrep
%define go_import_path  github.com/quasilyte/gogrep

Name:           gogrep
Version:        0.5.0
Release:        %autorelease
Summary:        Search Go code using syntax tree patterns
License:        BSD-3-Clause
URL:            https://github.com/quasilyte/gogrep
#!RemoteAsset:  sha256:a7df0adb083b8e85eee4708634b425996ff963cd0a90de4aed37ec21f8cd62bf
Source0:        https://github.com/quasilyte/gogrep/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/go-toolsmith/astequal)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/pprof)
BuildRequires:  go(github.com/quasilyte/perf-heatmap)
BuildRequires:  go(golang.org/x/exp/typeparams)

%description
gogrep searches Go source files using syntax tree patterns, with capture
variables, filters, and configurable output formatting.

%package     -n go-github-quasilyte-gogrep
Summary:        Go source for gogrep pattern matching
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/go-toolsmith/astequal)
Requires:       go(github.com/google/pprof)
Requires:       go(github.com/quasilyte/perf-heatmap)
Requires:       go(golang.org/x/exp/typeparams)

%description -n go-github-quasilyte-gogrep
This package provides the complete gogrep pattern matching library and
command sources for use by Go static analysis tools.

%build
%{go_common}
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
# The supported command is a separate module within the same release archive.
%__go build %{go_build_flags_default} -o %{_builddir}/gogrep ./cmd/gogrep

%install
install -D -m 0755 %{_builddir}/gogrep %{buildroot}%{_bindir}/gogrep
%buildsystem_golangmodules_install

%check -p
cat > %{_builddir}/gogrep-smoke.go <<'EOF'
package smoke
func example() { panic("offline") }
EOF
%{buildroot}%{_bindir}/gogrep -no-color -format '{{.Match}}' %{_builddir}/gogrep-smoke.go 'panic($_)' > %{_builddir}/gogrep-actual
printf '%%s\n' 'panic("offline")' > %{_builddir}/gogrep-expected
cmp %{_builddir}/gogrep-expected %{_builddir}/gogrep-actual

%files
%doc README.md _docs/gogrep_cli.md
%license LICENSE
%{_bindir}/gogrep

%files -n go-github-quasilyte-gogrep
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
