# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           pegomock
%define go_import_path  github.com/petergtz/pegomock
# modelgen/gomock tests vendored_package from the deleted vendor/ directory.
%define go_test_exclude %{go_import_path}/modelgen/gomock

Name:           go-github-petergtz-pegomock
Version:        2.9.0
Release:        %autorelease
Summary:        Go mocking framework based on interfaces
License:        Apache-2.0
URL:            https://github.com/petergtz/pegomock
#!RemoteAsset:  sha256:1b2e63d2610fe37456b62544699fb060f29052f0f741081be09ffa4c876475c0
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Root GOPATH tests suffice in offline %check; "with Go modules" specs expect module mode/network,
# and two dsl_test specs hardcode Go 1.1x %#v http.Request struct fields before Go 1.24 additions.
BuildOption(check):  -ginkgo.skip="with Go modules|Fails when http\.Request-parameter|formats params in interactions"

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/alecthomas/kingpin/v2)
BuildRequires:  go(github.com/onsi/ginkgo)
BuildRequires:  go(github.com/onsi/gomega)
BuildRequires:  go(golang.org/x/tools)

Provides:       go(github.com/petergtz/pegomock) = %{version}

Requires:       go(github.com/alecthomas/kingpin/v2)
Requires:       go(github.com/onsi/gomega)
Requires:       go(golang.org/x/tools)

%description
pegomock is a Go mocking framework inspired by Mockito, providing fluent
mock generation and verification helpers.

%prep -a
# Drop bundled vendor tree, adapt kingpin.v2 import, and use first GOPATH entry in multi-entry %check GOPATH.
rm -rf vendor
sed -i 's|"gopkg.in/alecthomas/kingpin.v2"|"github.com/alecthomas/kingpin/v2"|g' \
    pegomock/main.go pegomock/main_test.go pegomock/watch/watch.go
sed -i 's|build\.Default\.GOPATH|filepath.SplitList(build.Default.GOPATH)[0]|g' \
    pegomock/main_test.go pegomock/watch/watch_test.go

%check -p
# Generate mock_display_test.go before %check runs tests alphabetically (root package precedes generate_test_mocks).
_pegomock_gen=%{_builddir}/go-gen/src/%{go_import_path}
rm -rf %{_builddir}/go-gen
install -d "$(dirname "$_pegomock_gen")"
cp -a . "$_pegomock_gen"
pushd "$_pegomock_gen" >/dev/null
GO111MODULE=off GOPATH=%{_builddir}/go-gen:%{_datadir}/gocode %{__go} test ./generate_test_mocks/xtools_go_loader
popd >/dev/null
cp -p "$_pegomock_gen/mock_display_test.go" ./mock_display_test.go
rm -rf %{_builddir}/go-gen

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
