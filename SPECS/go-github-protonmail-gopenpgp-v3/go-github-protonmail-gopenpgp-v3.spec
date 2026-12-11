# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gopenpgp
%define go_import_path  github.com/ProtonMail/gopenpgp/v3

Name:           go-github-protonmail-gopenpgp-v3
Version:        3.4.1
Release:        %autorelease
Summary:        High-level OpenPGP library for Go
License:        MIT
URL:            https://github.com/ProtonMail/gopenpgp
#!RemoteAsset:  sha256:0865a06ae9af1ed388b8c346a50860b7cbba89d9163a9577e45d12ce66764f96
Source0:        https://github.com/ProtonMail/gopenpgp/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/ProtonMail/go-crypto)
BuildRequires:  go(github.com/ProtonMail/go-crypto/openpgp)
BuildRequires:  go(github.com/ProtonMail/go-crypto/openpgp/packet)
BuildRequires:  go(github.com/ProtonMail/go-mime)
BuildRequires:  go(github.com/cloudflare/circl)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/kr/pretty)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(gopkg.in/check.v1)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

%description
GopenPGP provides high-level OpenPGP operations for key management,
encryption, decryption, signatures, and verification.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
