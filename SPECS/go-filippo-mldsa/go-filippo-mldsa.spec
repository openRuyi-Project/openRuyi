# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           mldsa
%define go_import_path  filippo.io/mldsa

Name:           go-filippo-mldsa
Version:        1.0.0
Release:        %autorelease
Summary:        FIPS 204 ML-DSA post-quantum signature implementation for Go
License:        BSD-3-Clause
URL:            https://github.com/FiloSottile/mldsa
#!RemoteAsset:  sha256:7e5abeee9976a26c1d0a6d89aa2f30d4916d4b762f8c4efab8e34677ed68bbe7
Source0:        https://github.com/FiloSottile/mldsa/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Skip Wycheproof tests whose helper attempts an offline go mod download.
BuildOption(check):  -skip 'Wycheproof$'

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
filippo.io/mldsa implements the FIPS 204 ML-DSA post-quantum signature
algorithm and X.509 ML-DSA key support for Go toolchains prior to Go 1.27.

%prep -a
# Remove standalone schema code-generation submodule requiring unshipped tools.
rm -rf internal/cryptotest/wycheproof/_schema

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
