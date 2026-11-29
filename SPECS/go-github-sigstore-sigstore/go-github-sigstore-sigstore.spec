# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           sigstore
%define go_import_path  github.com/sigstore/sigstore
%define go_test_exclude %{go_import_path}/pkg/tuf

Name:           go-github-sigstore-sigstore
Version:        1.11.1
Release:        %autorelease
Summary:        Common Go cryptographic utilities for Sigstore projects
License:        Apache-2.0
URL:            https://github.com/sigstore/sigstore
#!RemoteAsset:  sha256:6c8329abecbbe0204a5291a9a33878d8721f1d2b5e9192759f0315cfbe8dff7a
Source0:        https://github.com/sigstore/sigstore/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Skip tests dialing external OIDC discovery endpoints; pkg/tuf tests dial TUF CDN.
BuildOption(check):  -skip '^TestProviderIsAzureBacked$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/coreos/go-oidc/v3)
BuildRequires:  go(github.com/go-jose/go-jose/v4)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/go-containerregistry)
BuildRequires:  go(github.com/pkg/browser)
BuildRequires:  go(github.com/secure-systems-lab/go-securesystemslib)
BuildRequires:  go(github.com/sigstore/protobuf-specs)
BuildRequires:  go(github.com/theupdateframework/go-tuf)
BuildRequires:  go(github.com/tink-crypto/tink-go/v2)
BuildRequires:  go(github.com/youmark/pkcs8)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(golang.org/x/term)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/coreos/go-oidc/v3)
Requires:       go(github.com/go-jose/go-jose/v4)
Requires:       go(github.com/google/go-containerregistry)
Requires:       go(github.com/pkg/browser)
Requires:       go(github.com/secure-systems-lab/go-securesystemslib)
Requires:       go(github.com/sigstore/protobuf-specs)
Requires:       go(github.com/theupdateframework/go-tuf)
Requires:       go(github.com/tink-crypto/tink-go/v2)
Requires:       go(github.com/youmark/pkcs8)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/oauth2)
Requires:       go(golang.org/x/term)

%description
github.com/sigstore/sigstore provides shared Go packages for signing, verifying,
DSSE envelopes, OIDC identity flows, TUF root management, and plugin KMS
interfaces across the Sigstore ecosystem.

%prep -a
# Remove cloud-provider KMS submodules, browser e2e tests, and standalone fuzz/cliplugin modules.
rm -rf hack pkg/signature/kms/aws pkg/signature/kms/azure pkg/signature/kms/gcp pkg/signature/kms/hashivault \
       pkg/oauth/oidc/interactive_e2e_test.go pkg/oauthflow/e2e_test.go \
       test/cliplugin test/e2e test/fuzz

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
