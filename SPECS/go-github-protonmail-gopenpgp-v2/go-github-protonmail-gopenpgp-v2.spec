# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gopenpgp
%define go_import_path  github.com/ProtonMail/gopenpgp/v2

Name:           go-github-protonmail-gopenpgp-v2
Version:        2.7.1
Release:        %autorelease
Summary:        High-level OpenPGP interface for Go
License:        MIT
URL:            https://github.com/ProtonMail/gopenpgp
#!RemoteAsset:  sha256:8cfcf1ea9968f7649f2531026ebf237ce04f4de06deaf14fbead6f1437cdfdac
Source0:        https://github.com/ProtonMail/gopenpgp/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Test: support current compression and signature metadata.
Patch2000:      2000-test-current-compression-and-notations.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/ProtonMail/go-crypto)
BuildRequires:  go(github.com/ProtonMail/go-mime)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/crypto)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/ProtonMail/go-crypto)
Requires:       go(github.com/ProtonMail/go-mime)
Requires:       go(github.com/pkg/errors)
Requires:       go(golang.org/x/crypto)

%description
Gopenpgp provides OpenPGP encryption, decryption, signing, verification
and key management APIs.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
