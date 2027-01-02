# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tools-golang
%define go_import_path  github.com/spdx/tools-golang

Name:           go-github-spdx-tools-golang
Version:        0.5.7
Release:        %autorelease
Summary:        Go library for github.com/spdx/tools-golang
License:        Apache-2.0
URL:            https://github.com/spdx/tools-golang
#!RemoteAsset:  sha256:f0360a7282113866aeb99333409a780bc8519b82463d6209bee6a3b5104f7045
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/anchore/go-struct-converter)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/spdx/gordf)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(sigs.k8s.io/yaml)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/anchore/go-struct-converter)
Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/spdx/gordf)
Requires:       go(github.com/stretchr/testify)
Requires:       go(sigs.k8s.io/yaml)

%description
This package provides the Go library source for github.com/spdx/tools-golang.

%files
%doc CONTRIBUTING.md README.md
%license LICENSE.code LICENSE.docs
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
