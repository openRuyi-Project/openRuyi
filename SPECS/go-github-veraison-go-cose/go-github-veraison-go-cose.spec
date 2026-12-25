# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-cose
%define go_import_path  github.com/veraison/go-cose

Name:           go-github-veraison-go-cose
Version:        1.3.0
Release:        %autorelease
Summary:        RFC 9052 / RFC 9053 CBOR Object Signing and Encryption library for Go
License:        Apache-2.0
URL:            https://github.com/veraison/go-cose
#!RemoteAsset:  sha256:7fb0821047e8f908f3c8df7c2bf77928f25c10281e584cb8a8426dcb96db965d
Source0:        https://github.com/veraison/go-cose/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Disable Go 1.26 vet checks and skip tests asserting legacy fxamacker/cbor error-string formatting.
BuildOption(check):  -vet=off -skip '^(TestConformance|TestNewVerifier|TestProtectedHeader_UnmarshalCBOR|TestUnprotectedHeader_UnmarshalCBOR|TestKey_UnmarshalCBOR)$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/fxamacker/cbor/v2)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/fxamacker/cbor/v2)

%description
go-cose is a Go implementation of CBOR Object Signing and Encryption (COSE,
RFC 9052 and RFC 9053), supporting Sign1, Sign, Mac, and Mac0 messages.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
