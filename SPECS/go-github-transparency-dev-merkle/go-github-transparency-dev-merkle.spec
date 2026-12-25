# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           merkle
%define go_import_path  github.com/transparency-dev/merkle

Name:           go-github-transparency-dev-merkle
Version:        0.0.2
Release:        %autorelease
Summary:        Merkle tree interfaces and proof verification for Go
License:        Apache-2.0
URL:            https://github.com/transparency-dev/merkle
#!RemoteAsset:  sha256:04035cce0a448120efcec437d6e0c4737566735ee70bc9e2d7e3b75f35367bdc
Source0:        https://github.com/transparency-dev/merkle/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp)

Provides:       go(%{go_import_path}) = %{version}

%description
github.com/transparency-dev/merkle provides Merkle tree abstractions and
inclusion and consistency proof verification primitives used by transparency
logs.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
