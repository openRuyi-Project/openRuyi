# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-cvss
%define go_import_path  github.com/pandatix/go-cvss
# Benchmark and differential fuzz packages depend on unpackaged github.com/attwad/gocvss.
%define go_test_exclude %{shrink:
    %{go_import_path}/benchmarks
    %{go_import_path}/differential
}

Name:           go-github-pandatix-go-cvss
Version:        0.6.2
Release:        %autorelease
Summary:        Go library for github.com/pandatix/go-cvss
License:        MIT
URL:            https://github.com/pandatix/go-cvss
#!RemoteAsset:  sha256:8740f1803d25950c8d848747d0f1c76c4db63548ba1cd04325416e5944fef2f5
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/facebookincubator/nvdtools)
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/stretchr/testify)

%description
This package provides the Go library source for github.com/pandatix/go-cvss.

%files
%doc CONTRIBUTNG.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
