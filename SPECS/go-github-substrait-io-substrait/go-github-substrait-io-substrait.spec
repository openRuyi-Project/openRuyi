# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           substrait
%define go_import_path  github.com/substrait-io/substrait

Name:           go-github-substrait-io-substrait
Version:        0.87.0
Release:        %autorelease
Summary:        Substrait query plan definitions
License:        Apache-2.0
URL:            https://github.com/substrait-io/substrait
#!RemoteAsset:  sha256:9f9327ca290579657f2b9010f4e82a840a9b65d75c0e0dd35af43c19e3d23e2e
Source0:        https://github.com/substrait-io/substrait/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Substrait format and extension definitions
embedded by Go query plan libraries.

%files
%doc README.md
%license .licenserc.yaml LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
