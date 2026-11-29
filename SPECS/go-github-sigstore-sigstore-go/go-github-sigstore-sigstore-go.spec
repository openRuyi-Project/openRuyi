# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           sigstore-go
%define go_import_path  github.com/sigstore/sigstore-go
# pkg/tuf tests import the go-tuf/v2 examples submodule omitted from packaging.
%define go_test_exclude %{go_import_path}/pkg/tuf

Name:           go-github-sigstore-sigstore-go
Version:        1.4.0
Release:        %autorelease
Summary:        Go library for signing and verifying Sigstore bundles
License:        Apache-2.0
URL:            https://github.com/sigstore/sigstore-go
#!RemoteAsset:  sha256:5b6de8c4c1b4d869c6638f489d4a8910b84a6fcf87e82ef791fa0009fce61e07
Source0:        https://github.com/sigstore/sigstore-go/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/cyberphone/json-canonicalization)
BuildRequires:  go(github.com/digitorus/timestamp)
BuildRequires:  go(github.com/go-openapi/runtime)
BuildRequires:  go(github.com/go-openapi/strfmt)
BuildRequires:  go(github.com/google/certificate-transparency-go)
BuildRequires:  go(github.com/in-toto/attestation)
BuildRequires:  go(github.com/in-toto/in-toto-golang)
BuildRequires:  go(github.com/secure-systems-lab/go-securesystemslib)
BuildRequires:  go(github.com/sigstore/protobuf-specs)
BuildRequires:  go(github.com/sigstore/rekor)
BuildRequires:  go(github.com/sigstore/rekor-tiles/v2)
BuildRequires:  go(github.com/sigstore/sigstore)
BuildRequires:  go(github.com/sigstore/timestamp-authority/v2)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/theupdateframework/go-tuf/v2)
BuildRequires:  go(github.com/transparency-dev/formats)
BuildRequires:  go(github.com/transparency-dev/merkle)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(google.golang.org/protobuf)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/cyberphone/json-canonicalization)
Requires:       go(github.com/digitorus/timestamp)
Requires:       go(github.com/go-openapi/runtime)
Requires:       go(github.com/go-openapi/strfmt)
Requires:       go(github.com/google/certificate-transparency-go)
Requires:       go(github.com/in-toto/attestation)
Requires:       go(github.com/secure-systems-lab/go-securesystemslib)
Requires:       go(github.com/sigstore/protobuf-specs)
Requires:       go(github.com/sigstore/rekor)
Requires:       go(github.com/sigstore/rekor-tiles/v2)
Requires:       go(github.com/sigstore/sigstore)
Requires:       go(github.com/sigstore/timestamp-authority/v2)
Requires:       go(github.com/stretchr/testify)
Requires:       go(github.com/theupdateframework/go-tuf/v2)
Requires:       go(github.com/transparency-dev/formats)
Requires:       go(github.com/transparency-dev/merkle)
Requires:       go(golang.org/x/mod)
Requires:       go(google.golang.org/protobuf)

%description
github.com/sigstore/sigstore-go provides high-level Go packages for creating,
parsing, and offline-verifying Sigstore bundles, TUF roots, and attestations.

%prep -a
# Remove example binaries/submodules while keeping examples/*.json test fixtures for pkg/root tests.
rm -rf docs examples/custom-certificate-validator examples/oci-image-verification \
       examples/sigstore-go-signing examples/sigstore-go-verification test/conformance

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
