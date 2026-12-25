# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           deps.dev
%define go_import_path  deps.dev
%define commit_id       3890182485f35c70a39dd24ff6e874932dba8982
# Exclude example/benchmark/fixture-only subtrees with external go.mod scopes.
%define go_test_exclude %{shrink:
    %{go_import_path}/examples
}
%define go_test_exclude_glob %{shrink:
    %{go_import_path}/examples/*
}

Name:           go-deps-dev
Version:        0+git20241218.3890182
Release:        %autorelease
Summary:        Go library for deps.dev
License:        Apache-2.0
URL:            https://github.com/google/deps.dev
#!RemoteAsset:  sha256:33ec4567e6e213ce9a7b55459d389b721a211fb412055e3d805ef78e634c191c
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n deps.dev-%{commit_id}
# Legacy %q format verbs in internal/attr/set_test.go, semver, and resolve/npm trigger Go vet errors.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(golang.org/x/sync/errgroup)
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(google.golang.org/genproto)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)

Provides:       go(deps.dev) = %{version}
Provides:       go(deps.dev/api/v3) = %{version}
Provides:       go(deps.dev/api/v3alpha) = %{version}
Provides:       go(deps.dev/util/maven) = %{version}
Provides:       go(deps.dev/util/resolve) = %{version}
Provides:       go(deps.dev/util/semver) = %{version}

Requires:       go(golang.org/x/sync/errgroup)
Requires:       go(golang.org/x/time)
Requires:       go(google.golang.org/genproto)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)

%description
This package provides the Go library source for deps.dev.

%files
%doc CONTRIBUTING.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
