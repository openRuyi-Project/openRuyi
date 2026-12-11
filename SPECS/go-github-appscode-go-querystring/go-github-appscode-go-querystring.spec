# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-querystring
%define go_import_path  github.com/appscode/go-querystring
%define commit_id       0126cfb3f1dc04c68153a509c79e769ecb419a42

Name:           go-github-appscode-go-querystring
Version:        0+git20261212.0126cfb
Release:        %autorelease
Summary:        Go structure encoding for URL query strings
License:        BSD-3-Clause
URL:            https://github.com/appscode/go-querystring
#!RemoteAsset:  sha256:eddfd5305e9d28950bb4fbe16d8e8e4fccc81b0474b6e32715350a347d1ec2c8
Source0:        https://github.com/appscode/go-querystring/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# query: format structures with value verbs in tests
Patch2000:      2000-format-structure-test-values.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Go-querystring encodes Go structures into URL query parameters, with
field tags controlling names and serialization options.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
