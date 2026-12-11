# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           ginkgo
%define go_import_path  github.com/bsm/ginkgo/v2
# Internal generator templates reference ginkgo/v2 examples; exclude generator and fixture trees.
%define go_test_exclude %{shrink:
    %{go_import_path}/ginkgo/generators
    %{go_import_path}/ginkgo/performance/_fixtures/performance_fixture
}

Name:           go-github-bsm-ginkgo-v2
Version:        2.12.0
Release:        %autorelease
Summary:        Stripped-down Ginkgo BDD testing framework fork used by go-redis
License:        MIT
URL:            https://github.com/bsm/ginkgo
#!RemoteAsset:  sha256:013a67bc9dbc6972676f1fb9c721c45c099957507478009b3b74f9e48ea27eda
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.27 vet rejects non-constant fmt.Fprintf format strings in core_dsl and cli helpers.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/bsm/gomega)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/tools)

Provides:       go(github.com/bsm/ginkgo/v2) = %{version}

Requires:       go(github.com/bsm/gomega)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/tools)

%description
bsm/ginkgo is a minimal fork of Ginkgo v2 trimmed for lightweight library
testing with minimal transitive dependencies.

%prep -a
rm -rf ginkgo/generators ginkgo/performance/_fixtures

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
