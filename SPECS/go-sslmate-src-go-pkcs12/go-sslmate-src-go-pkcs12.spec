# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-pkcs12
%define go_import_path  software.sslmate.com/src/go-pkcs12

Name:           go-sslmate-src-go-pkcs12
Version:        0.7.3
Release:        %autorelease
Summary:        PKCS#12 encoding and decoding for Go
License:        BSD-3-Clause
URL:            https://github.com/SSLMate/go-pkcs12
#!RemoteAsset:  sha256:ca07c9b27da8328e69068e4fecfbd47e7b0334b9c3f8561315ab7f20991d904f
Source0:        https://github.com/SSLMate/go-pkcs12/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/crypto)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(golang.org/x/crypto)

%description
This package encodes and decodes PKCS#12 archives containing certificates
and private keys.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
