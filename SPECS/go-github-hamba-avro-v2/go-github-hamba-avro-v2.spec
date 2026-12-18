# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           avro
%define go_import_path  github.com/hamba/avro/v2

Name:           go-github-hamba-avro-v2
Version:        2.31.0
Release:        %autorelease
Summary:        Apache Avro encoding for Go
License:        MIT
URL:            https://github.com/hamba/avro
#!RemoteAsset:  sha256:0b8246980dc2ea60a09a7dffa912fc91eaf050ce5e2caf3f814b56678f0f9e14
Source0:        https://github.com/hamba/avro/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# ocf: test compressed records without fixing DEFLATE size
Patch2000:      2000-deflate-roundtrip.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/ettle/strcase)
BuildRequires:  go(github.com/go-viper/mapstructure/v2)
BuildRequires:  go(github.com/golang/snappy)
BuildRequires:  go(github.com/json-iterator/go)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/modern-go/concurrent)
BuildRequires:  go(github.com/modern-go/reflect2)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

%description
This library parses Avro schemas and encodes and decodes Avro data,
including object container files and schema resolution.

%files
%doc README.md
%license LICENCE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
