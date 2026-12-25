# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           unqueryvet
%define go_import_path  github.com/MirrexOne/unqueryvet

Name:           unqueryvet
Version:        1.5.4
Release:        %autorelease
Summary:        Analyze SQL queries in Go source
License:        MIT
URL:            https://github.com/MirrexOne/unqueryvet
#!RemoteAsset:  sha256:87216d4b0d1d5efbcd94b830109f629ffb68738cb4b911fa7b855b3dd32ec283
Source0:        https://github.com/MirrexOne/unqueryvet/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/charmbracelet/bubbles)
BuildRequires:  go(github.com/charmbracelet/bubbletea)
BuildRequires:  go(github.com/charmbracelet/lipgloss)
BuildRequires:  go(github.com/expr-lang/expr)
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(gopkg.in/yaml.v3)

# The analyzer invokes go through x/tools to load target packages.
Requires:       go

%description
unqueryvet checks SQL queries for wildcard selections, injection risks,
transaction leaks and repeated queries. It includes a command-line analyzer
and a language server for editor integration.

%package     -n go-github-mirrexone-unqueryvet
Summary:        Go source for unqueryvet
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/charmbracelet/bubbles)
Requires:       go(github.com/charmbracelet/bubbletea)
Requires:       go(github.com/charmbracelet/lipgloss)
Requires:       go(github.com/expr-lang/expr)
Requires:       go(golang.org/x/tools)
Requires:       go(gopkg.in/yaml.v3)

%description -n go-github-mirrexone-unqueryvet
This package contains the complete unqueryvet library, command and test sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -ldflags "-X %{go_import_path}/internal/version.Version=%{version}" -o %{_builddir}/unqueryvet %{go_import_path}/cmd/unqueryvet
%__go build %{go_build_flags_default} -ldflags "-X %{go_import_path}/internal/version.Version=%{version}" -o %{_builddir}/unqueryvet-lsp %{go_import_path}/cmd/unqueryvet-lsp

%install
install -D -m 0755 %{_builddir}/unqueryvet %{buildroot}%{_bindir}/unqueryvet
install -D -m 0755 %{_builddir}/unqueryvet-lsp %{buildroot}%{_bindir}/unqueryvet-lsp
%buildsystem_golangmodules_install

%install -a
# Editor-plugin build caches and bootstrap binaries are not Go source payload.
rm -rf %{buildroot}%{go_sys_gopath}/%{go_import_path}/extensions/goland/build \
    %{buildroot}%{go_sys_gopath}/%{go_import_path}/extensions/goland/.gradle
rm -f %{buildroot}%{go_sys_gopath}/%{go_import_path}/extensions/goland/gradle/wrapper/gradle-wrapper.jar

%check -a
# Exercise the installed command with accepted and rejected input offline.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
%{buildroot}%{_bindir}/unqueryvet -version | grep -F "version %{version}"
%{buildroot}%{_bindir}/unqueryvet-lsp -version | grep -Fx "unqueryvet-lsp %{version}"
mkdir -p %{_builddir}/unqueryvet-smoke/good %{_builddir}/unqueryvet-smoke/bad
cd %{_builddir}/unqueryvet-smoke
cat > go.mod <<'EOF'
module example.org/unqueryvet-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
func query() string { sql := "SELECT id FROM users"; return sql }
EOF
cat > bad/sample.go <<'EOF'
package smoke
func query() string { sql := "SELECT * FROM users"; return sql }
EOF
%{buildroot}%{_bindir}/unqueryvet ./good
if %{buildroot}%{_bindir}/unqueryvet ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'avoid SELECT *' diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/unqueryvet
%{_bindir}/unqueryvet-lsp

%files -n go-github-mirrexone-unqueryvet
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
