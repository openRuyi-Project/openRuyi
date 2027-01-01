# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tink-go
%define go_import_path  github.com/tink-crypto/tink-go/v2

Name:           go-github-tink-crypto-tink-go-v2
Version:        2.8.0
Release:        %autorelease
Summary:        Multi-language, cross-platform cryptographic library for Go (v2)
License:        Apache-2.0
URL:            https://github.com/tink-crypto/tink-go
#!RemoteAsset:  sha256:e47db9d012b61c14cbc33ebba91236f829eacea60328cc99ff1783c0d491ccbb
Source0:        https://github.com/tink-crypto/tink-go/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Disable Go 1.26 vet format checks on uint32 %q calls in Tink proto serialization helpers.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/c2sp/wycheproof)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(google.golang.org/protobuf)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/c2sp/wycheproof)
Requires:       go(golang.org/x/crypto)
Requires:       go(google.golang.org/protobuf)

%description
tink-go/v2 provides Google Tink cryptographic primitives in Go including AEAD,
digital signatures, MACs, hybrid encryption, JWT, and keyset management.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
