# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-sarif
%define go_import_path  github.com/owenrumney/go-sarif
# Exclude example/benchmark/fixture-only subtrees with external go.mod scopes.
%define go_test_exclude %{shrink:
    %{go_import_path}/example
}

Name:           go-github-owenrumney-go-sarif
Version:        2.3.3
Release:        %autorelease
Summary:        Go library for github.com/owenrumney/go-sarif
License:        Unlicense
URL:            https://github.com/owenrumney/go-sarif
#!RemoteAsset:  sha256:75d74e8489fc2adb3b857438817e06e8f415f437126b3e9888e2b8d3c9d3cec7
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/zclconf/go-cty)

Provides:       go(github.com/owenrumney/go-sarif) = %{version}
Provides:       go(github.com/owenrumney/go-sarif/v2) = %{version}

Requires:       go(github.com/zclconf/go-cty)

%description
This package provides the Go library source for github.com/owenrumney/go-sarif.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
