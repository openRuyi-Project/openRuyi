# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-pkcs12
%define go_import_path  software.sslmate.com/src/go-pkcs12

Name:           go-sslmate-go-pkcs12
Version:        0.5.0
Release:        %autorelease
Summary:        Go library for encoding and decoding PKCS#12 archives
License:        BSD-3-Clause
URL:            https://github.com/SSLMate/go-pkcs12
#!RemoteAsset:  sha256:8f4349ef0a376a08d88abebfeee3486330379b8622007052ac4b313bc5c4c0bc
Source0:        https://github.com/SSLMate/go-pkcs12/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/crypto)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(golang.org/x/crypto)

%description
software.sslmate.com/src/go-pkcs12 provides Go support for decoding and
encoding PKCS#12 certificates, private keys, and trust stores.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
