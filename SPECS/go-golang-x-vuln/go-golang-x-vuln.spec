# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           vuln
%define go_import_path  golang.org/x/vuln
# Exclude example/benchmark/fixture-only subtrees with external go.mod scopes, plus
# internal/vulncheck and cmd/govulncheck whose tests require deprecated
# golang.org/x/tools/go/packages/packagestest (moved to internal/packagestest in x/tools 0.50.0).
%define go_test_exclude %{shrink:
    %{go_import_path}/cmd/govulncheck
    %{go_import_path}/cmd/govulncheck/testdata
    %{go_import_path}/internal/buildinfo
    %{go_import_path}/internal/vulncheck
}
%define go_test_exclude_glob %{shrink:
    %{go_import_path}/cmd/govulncheck/integration/*
    %{go_import_path}/cmd/govulncheck/testdata/*
}

Name:           go-golang-x-vuln
Version:        1.0.4
Release:        %autorelease
Summary:        Go library for golang.org/x/vuln
License:        BSD-3-Clause
URL:            https://github.com/golang/vuln
#!RemoteAsset:  sha256:11fc5678f7d1d838b4dd38032baf32cd244d029dbe6a4a3e7d88a5e7ccdaf4f0
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Root repo-hygiene tests invoke govet/staticcheck/misspell/unparam/go-mod-tidy/bash checks incompatible with GO111MODULE=off.
BuildOption(check):  -skip '^TestBashChecks$|^TestGovulncheck$|^TestStaticCheck$|^TestUnparam$|^TestVet$|^TestMisspell$|^TestGoModTidy$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/client9/misspell)
BuildRequires:  go(github.com/containernetworking/cni)
BuildRequires:  go(github.com/evanphx/json-patch)
BuildRequires:  go(github.com/go-git/go-git/v5)
BuildRequires:  go(github.com/google/go-cmdtest)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/opencontainers/selinux)
BuildRequires:  go(github.com/prometheus/client_golang)
BuildRequires:  go(github.com/tidwall/gjson)
BuildRequires:  go(go.uber.org/zap)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(gopkg.in/yaml.v2)
BuildRequires:  go(honnef.co/go/tools)
BuildRequires:  go(mvdan.cc/unparam)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/containernetworking/cni)
Requires:       go(github.com/evanphx/json-patch)
Requires:       go(github.com/go-git/go-git/v5)
Requires:       go(github.com/google/go-cmdtest)
Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/opencontainers/selinux)
Requires:       go(github.com/prometheus/client_golang)
Requires:       go(github.com/tidwall/gjson)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/mod)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/text)
Requires:       go(golang.org/x/tools)
Requires:       go(google.golang.org/grpc)
Requires:       go(gopkg.in/yaml.v2)
Requires:       go(mvdan.cc/unparam)

%description
This package provides the Go library source for golang.org/x/vuln.

%install -a
# Remove binary test fixtures from shipped noarch source tree while keeping them for %check.
find %{buildroot}%{go_sys_gopath}/%{go_import_path}/cmd/govulncheck/testdata \
    -name 'vuln_dont_run_me' -delete

%files
%doc CONTRIBUTING.md README.md
%license LICENSE PATENTS
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
