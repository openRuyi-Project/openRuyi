# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           drpc
%define go_import_path  storj.io/drpc

Name:           go-storj-drpc
Version:        1.0.0
Release:        %autorelease
Summary:        Lightweight RPC framework for Go
License:        MIT
URL:            https://github.com/storj/drpc
#!RemoteAsset:  sha256:0ff8fb1b55f8cd48a2f2f4fbe413b5b6bb4455db94960711f0ed74e6e07fca56
Source0:        https://github.com/storj/drpc/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/zeebo/assert)
BuildRequires:  go(github.com/zeebo/errs)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(google.golang.org/protobuf/types)

Provides:       go(%{go_import_path}) = %{version}

%description
DRPC provides a compact RPC transport and generated service interfaces
for Go applications using Protocol Buffers messages.

%prep -a
# Examples are separately versioned application modules.
rm -rf examples
# Cross-version compatibility is a separate multi-module harness.
rm -rf internal/backcompat
# gRPC interoperability is a separately versioned test module.
rm -rf internal/grpccompat
# Twirp interoperability is a separately versioned test module.
rm -rf internal/twirpcompat
# The integration runner is a separately versioned test module.
rm -rf internal/integration

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
