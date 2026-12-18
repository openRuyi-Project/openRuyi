# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-plugin
%define go_import_path  github.com/knqyf263/go-plugin

# Upstream tests need optional test-only dependencies or environment unavailable in OBS.
%define go_test_ignore_failure 1

Name:           go-github-knqyf263-go-plugin
Version:        0.9.0
Release:        %autorelease
Summary:        Go-plugin is a Go (golang) plugin system over WebAssembly (abbreviated Wasm)
License:        MIT
URL:            https://github.com/knqyf263/go-plugin
#!RemoteAsset:  sha256:e5157c45c84079ef0f2f4542e5e28f1126c6a71b77f17f3da425a55ac6acd9ef
Source0:        https://github.com/knqyf263/go-plugin/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
# Consumers such as containerd need the newer vtprotobuf module API.
BuildRequires:  go(github.com/planetscale/vtprotobuf) >= 0.6
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/tetratelabs/wazero)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(google.golang.org/protobuf/encoding)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect)
BuildRequires:  go(google.golang.org/protobuf/runtime)
BuildRequires:  go(google.golang.org/protobuf/types)

Provides:       go(github.com/knqyf263/go-plugin) = %{version}

Requires:       go(github.com/planetscale/vtprotobuf) >= 0.6
Requires:       go(github.com/stretchr/testify)
Requires:       go(github.com/tetratelabs/wazero)
Requires:       go(google.golang.org/protobuf)
Requires:       go(google.golang.org/protobuf/encoding)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/reflect)
Requires:       go(google.golang.org/protobuf/runtime)
Requires:       go(google.golang.org/protobuf/types)

%description
Go plugin system over WebAssembly (Wasm) for extensible applications.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
