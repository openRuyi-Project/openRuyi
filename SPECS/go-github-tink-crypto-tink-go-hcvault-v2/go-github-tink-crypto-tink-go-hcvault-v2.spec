# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tink-go-hcvault
%define go_import_path  github.com/tink-crypto/tink-go-hcvault/v2

Name:           go-github-tink-crypto-tink-go-hcvault-v2
Version:        2.5.0
Release:        %autorelease
Summary:        HashiCorp Vault KMS integration for Tink in Go
License:        Apache-2.0
URL:            https://github.com/tink-crypto/tink-go-hcvault
#!RemoteAsset:  sha256:f73885f193f07fd5dd8d05d12fe6cd2537ab679e063f4e662763f237ddd605d2
Source0:        https://github.com/tink-crypto/tink-go-hcvault/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/hashicorp/vault/api)
BuildRequires:  go(github.com/tink-crypto/tink-go/v2)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/hashicorp/vault/api)
Requires:       go(github.com/tink-crypto/tink-go/v2)

%description
github.com/tink-crypto/tink-go-hcvault/v2 provides HashiCorp Vault Key
Management Service integration for Tink in Go.

%prep -a
rm -rf docs kokoro

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
