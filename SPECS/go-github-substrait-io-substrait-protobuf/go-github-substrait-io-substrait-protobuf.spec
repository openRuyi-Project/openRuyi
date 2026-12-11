# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           substrait-protobuf
%define go_import_path  github.com/substrait-io/substrait-protobuf/go

Name:           go-github-substrait-io-substrait-protobuf
Version:        0.85.0
Release:        %autorelease
Summary:        Substrait Protocol Buffers bindings for Go
License:        Apache-2.0
URL:            https://github.com/substrait-io/substrait-protobuf
#!RemoteAsset:  sha256:085ddd7f31560096a31dbb1f13ab1cf457c35c6e253951f2fbaa197f851435d6
Source0:        https://github.com/substrait-io/substrait-protobuf/archive/go/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(google.golang.org/protobuf/reflect/protoreflect)
BuildRequires:  go(google.golang.org/protobuf/runtime/protoimpl)
BuildRequires:  go(google.golang.org/protobuf/types)

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides generated Go Protocol Buffers bindings for
the Substrait relational query plan format.

%prep -a
# Package the complete go module from this monorepo archive.
cp LICENSE go/
cp README.md go/
find . -maxdepth 1 -mindepth 1 -not -name go -exec rm -rf {} +
shopt -s dotglob
mv go/* .
rmdir go

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
