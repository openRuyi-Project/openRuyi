# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-vex
%define go_import_path  github.com/openvex/go-vex

Name:           go-github-openvex-go-vex
Version:        0.2.7
Release:        %autorelease
Summary:        Go library for github.com/openvex/go-vex
License:        Apache-2.0
URL:            https://github.com/openvex/go-vex
#!RemoteAsset:  sha256:351eb8f2fda96d4f8ea86366c5fcc45067dce88b893407721dc1aeaa0fa98ecd
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/in-toto/in-toto-golang)
BuildRequires:  go(github.com/owenrumney/go-sarif)
BuildRequires:  go(github.com/package-url/packageurl-go)
BuildRequires:  go(github.com/shibumi/go-pathspec)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/in-toto/in-toto-golang)
Requires:       go(github.com/owenrumney/go-sarif)
Requires:       go(github.com/package-url/packageurl-go)
Requires:       go(github.com/shibumi/go-pathspec)
Requires:       go(gopkg.in/yaml.v3)

%description
This package provides the Go library source for github.com/openvex/go-vex.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
