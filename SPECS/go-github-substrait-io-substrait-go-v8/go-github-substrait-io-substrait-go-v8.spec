# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           substrait-go
%define go_import_path  github.com/substrait-io/substrait-go/v8

Name:           go-github-substrait-io-substrait-go-v8
Version:        8.1.1
Release:        %autorelease
Summary:        Substrait relational query plans for Go
License:        Apache-2.0
URL:            https://github.com/substrait-io/substrait-go
#!RemoteAsset:  sha256:c0e9f3d968c753caa90ee3982049eee8ab57b77bda9e3e90ac7d4ae16d004e38
Source0:        https://github.com/substrait-io/substrait-go/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(cloud.google.com/go)
BuildRequires:  go(github.com/antlr4-go/antlr/v4)
BuildRequires:  go(github.com/cockroachdb/apd/v3)
BuildRequires:  go(github.com/creasty/defaults)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/goccy/go-yaml)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/kr/pretty)
BuildRequires:  go(github.com/lib/pq)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/rogpeppe/go-internal)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(github.com/substrait-io/substrait)
BuildRequires:  go(github.com/substrait-io/substrait-protobuf/go)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(google.golang.org/protobuf/encoding)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/types)
BuildRequires:  go(gopkg.in/check.v1)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

%description
These Go bindings construct, inspect, and serialize Substrait relational
query plans and their extension definitions.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
