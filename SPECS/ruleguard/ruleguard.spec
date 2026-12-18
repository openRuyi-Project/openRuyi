# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-ruleguard
%define go_import_path  github.com/quasilyte/go-ruleguard
# Tailscale v1.104.7 pins DSL 0.3.23; ruleguard v0.4.5 pins this rules commit.
%define dsl_version     0.3.23
%define rules_commit    028d6511ab714492b6db752158dc7b2ccca5bbbd
%define rules_version   0+git20261202.028d6511ab71
%global go_submodules %{expand:
github.com/quasilyte/go-ruleguard/dsl %{dsl_version}
github.com/quasilyte/go-ruleguard/rules %{rules_version}
}

Name:           ruleguard
Version:        0.4.5
Release:        %autorelease
Summary:        Go source analyzer with dynamically loaded rules
License:        BSD-3-Clause
URL:            https://github.com/quasilyte/go-ruleguard
#!RemoteAsset:  sha256:31b6ffb57c912ffc43b91e09551e72f11287924d03ee2bf8c01ad71961fca484
Source0:        https://github.com/quasilyte/go-ruleguard/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
#!RemoteAsset:  sha256:aebc71c8201bf3866d08c6fe2e99a6fee7792c05b33479de75b32fd968052585
Source1:        https://github.com/quasilyte/go-ruleguard/archive/dsl/v%{dsl_version}.tar.gz#/%{_name}-dsl-%{dsl_version}.tar.gz
#!RemoteAsset:  sha256:f236b064f6b9783b5e0b1a08b4cb580714b8490acefcc6fbfc9f9d9eefd70185
Source2:        https://github.com/quasilyte/go-ruleguard/archive/%{rules_commit}.tar.gz#/%{_name}-rules-%{rules_commit}.tar.gz
Source3:        ruleguard-wrapper.sh
BuildSystem:    golang

# x/tools removes imports made unused by the suggested fixes.
# https://github.com/golang/tools/commit/ce95316806720072658e58867f7426cee33c98b9
Patch2000:      2000-update-suggested-fix-imports.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/cespare/subcmd)
BuildRequires:  go(github.com/go-toolsmith/astcopy)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/quasilyte/gogrep)
BuildRequires:  go(github.com/quasilyte/stdinfo)
BuildRequires:  go(golang.org/x/exp/typeparams)
BuildRequires:  go(golang.org/x/tools)

# Rule loading invokes go env and go list and imports the installed DSL sources.
Requires:       go
Requires:       go-github-quasilyte-go-ruleguard = %{version}-%{release}

%description
ruleguard checks Go source with dynamically loaded syntax and type rules.
It includes the gorules command for inspecting and precompiling rule sets.

%package     -n go-github-quasilyte-go-ruleguard
Summary:        Go source for ruleguard and its rule definition modules
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Provides:       go(%{go_import_path}/dsl) = %{dsl_version}
Provides:       go(%{go_import_path}/rules) = %{rules_version}
Requires:       go(github.com/cespare/subcmd)
Requires:       go(github.com/go-toolsmith/astcopy)
Requires:       go(github.com/quasilyte/gogrep)
Requires:       go(github.com/quasilyte/stdinfo)
Requires:       go(golang.org/x/exp/typeparams)
Requires:       go(golang.org/x/tools)

%description -n go-github-quasilyte-go-ruleguard
This package contains the complete ruleguard libraries, DSL, bundled rules,
and command sources for integration into Go static analysis tools.

%prep
%autosetup -C -p1
# Arrange the independently versioned modules before creating the GOPATH copy.
mkdir dsl-source rules-source
tar -xf %{SOURCE1} -C dsl-source --strip-components=1
tar -xf %{SOURCE2} -C rules-source --strip-components=1
rm -rf dsl rules
cp -a dsl-source/dsl .
cp -a rules-source/rules .
cp dsl-source/LICENSE LICENSE.dsl
cp rules-source/LICENSE LICENSE.rules
rm -rf dsl-source rules-source
%{go_prep}

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -ldflags '-X github.com/quasilyte/go-ruleguard/analyzer.Version=%{version}' -o %{_builddir}/ruleguard ./cmd/ruleguard
%__go build %{go_build_flags_default} -o %{_builddir}/gorules ./cmd/gorules

%install
for command in ruleguard gorules; do
    install -D -m 0755 %{_builddir}/$command %{buildroot}%{_libexecdir}/ruleguard/$command
    install -D -m 0755 %{SOURCE3} %{buildroot}%{_bindir}/$command
    sed -i -e 's|@LIBEXECDIR@|%{_libexecdir}|g' -e 's|@GOPATH@|%{gopath}|g' %{buildroot}%{_bindir}/$command
done
%buildsystem_golangmodules_install

%check -p
%{buildroot}%{_libexecdir}/ruleguard/ruleguard -help
%{buildroot}%{_libexecdir}/ruleguard/gorules doc -help

%check -a
# Exercise both installed launchers and load the packaged DSL offline.
export GO111MODULE=off GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
export GOPATH=%{buildroot}%{gopath}
mkdir -p %{_builddir}/ruleguard-smoke/bin
cd %{_builddir}/ruleguard-smoke
for command in ruleguard gorules; do
    sed 's|exec %{_libexecdir}/ruleguard/|exec %{buildroot}%{_libexecdir}/ruleguard/|' \
        %{buildroot}%{_bindir}/$command > bin/$command
done
cat > rules.go <<'EOF'
//go:build ignore
package gorules
import "github.com/quasilyte/go-ruleguard/dsl"
func rejectPanic(m dsl.Matcher) {
    m.Match(`panic($x)`).Report("openRuyi rule loaded")
}
EOF
cat > input.go <<'EOF'
package smoke
func example() { panic("offline") }
EOF
sh bin/gorules doc -rules rules.go -json > rules.json
grep -F '"Name": "rejectPanic"' rules.json
# singlechecker returns 3 when the analyzer reports a diagnostic.
if sh bin/ruleguard -rules rules.go input.go > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F 'openRuyi rule loaded' diagnostics

%files
%doc README.md _docs/dsl.md
%license LICENSE LICENSE.dsl LICENSE.rules
%{_bindir}/ruleguard
%{_bindir}/gorules
%{_libexecdir}/ruleguard

%files -n go-github-quasilyte-go-ruleguard
%doc README.md
%license LICENSE LICENSE.dsl LICENSE.rules
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
