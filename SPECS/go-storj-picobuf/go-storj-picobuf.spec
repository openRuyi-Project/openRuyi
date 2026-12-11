# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           picobuf
%define go_import_path  storj.io/picobuf

Name:           go-storj-picobuf
Version:        0.0.4
Release:        %autorelease
Summary:        Compact Protocol Buffers interfaces for Go
License:        MIT
URL:            https://github.com/storj/picobuf
#!RemoteAsset:  sha256:049b302f747a2d35014e186c29a939b9d08bf29a18f2d96d0c54cf05845ecff4
Source0:        https://github.com/storj/picobuf/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/zeebo/assert)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect/protoreflect)
BuildRequires:  go(google.golang.org/protobuf/runtime/protoimpl)
BuildRequires:  go(google.golang.org/protobuf/types)

Provides:       go(%{go_import_path}) = %{version}

%description
Picobuf provides lightweight Protocol Buffers encoding and decoding
interfaces used by Storj services.

%prep -a
# This developer benchmark compares executable sizes against fixed amd64 compiler budgets.
# Serialization and protocol compatibility tests remain part of the library check.
rm -rf internal/sizebench

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
