# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           pkcs7
%define go_import_path  go.mozilla.org/pkcs7

Name:           go-go.mozilla-pkcs7
Version:        0.9.0
Release:        %autorelease
Summary:        PKCS#7 message support for Go
License:        MIT
URL:            https://github.com/mozilla-services/pkcs7
#!RemoteAsset:  sha256:ad35d0678d66f8e3edaa4d486b9512552d2703d7c8976c1dbc4154ea28ec97ee
Source0:        https://github.com/mozilla-services/pkcs7/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Test: enforce the current Go certificate signature policy.
Patch2000:      2000-test-current-certificate-policy.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  openssl
BuildRequires:  openssl

Provides:       go(%{go_import_path}) = %{version}

%description
This package parses, signs and verifies PKCS#7 messages and signatures.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
