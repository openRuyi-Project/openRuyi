# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           timestamp-authority
%define go_import_path  github.com/sigstore/timestamp-authority/v2

Name:           go-github-sigstore-timestamp-authority-v2
Version:        2.2.0
Release:        %autorelease
Summary:        RFC 3161 timestamp authority client and verification Go libraries
License:        Apache-2.0
URL:            https://github.com/sigstore/timestamp-authority
#!RemoteAsset:  sha256:3f3eb6bcc602258d51f4533214042d8840720d11f8e93b67dec63d144659ea4d
Source0:        https://github.com/sigstore/timestamp-authority/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/digitorus/pkcs7)
BuildRequires:  go(github.com/digitorus/timestamp)
BuildRequires:  go(github.com/go-chi/chi/v5)
BuildRequires:  go(github.com/go-openapi/errors)
BuildRequires:  go(github.com/go-openapi/runtime)
BuildRequires:  go(github.com/go-openapi/strfmt)
BuildRequires:  go(github.com/go-openapi/swag)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/sigstore/sigstore)
BuildRequires:  go(github.com/tink-crypto/tink-go-awskms/v3)
BuildRequires:  go(github.com/tink-crypto/tink-go-gcpkms/v2)
BuildRequires:  go(github.com/tink-crypto/tink-go-hcvault/v2)
BuildRequires:  go(github.com/tink-crypto/tink-go/v2)
BuildRequires:  go(go.uber.org/zap)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/digitorus/pkcs7)
Requires:       go(github.com/digitorus/timestamp)
Requires:       go(github.com/go-chi/chi/v5)
Requires:       go(github.com/go-openapi/errors)
Requires:       go(github.com/go-openapi/runtime)
Requires:       go(github.com/go-openapi/strfmt)
Requires:       go(github.com/go-openapi/swag)
Requires:       go(github.com/pkg/errors)
Requires:       go(github.com/sigstore/sigstore)
Requires:       go(github.com/tink-crypto/tink-go-awskms/v3)
Requires:       go(github.com/tink-crypto/tink-go-gcpkms/v2)
Requires:       go(github.com/tink-crypto/tink-go-hcvault/v2)
Requires:       go(github.com/tink-crypto/tink-go/v2)
Requires:       go(go.uber.org/zap)

%description
github.com/sigstore/timestamp-authority/v2 provides Go client, signer, X.509,
and RFC 3161 verification packages for the Sigstore Timestamp Authority.

%prep -a
# Remove server/CLI/fuzz packages; keep public client, generated client/models, signer (including Tink KMS), X.509, and verification packages and tests.
rm -rf cmd docs hack pkg/api pkg/generated/restapi pkg/ntpmonitor pkg/server pkg/tests release test
# Adapt go-swagger v0.33 ContextualTransport calls to openRuyi's go-openapi/runtime 0.29.4 ClientTransport.
sed -i \
    -e 's/runtime\.ContextualTransport/runtime.ClientTransport/g' \
    -e 's/result, err := a\.transport\.SubmitContext(ctx, op)/op.Context = ctx; result, err := a.transport.Submit(op)/g' \
    pkg/client/mock/mock_tsa_client.go \
    pkg/generated/client/timestamp/timestamp_client.go \
    pkg/generated/client/timestamp_authority_client.go
# Drop cloud-provider KMS blank registrations unavailable in openRuyi while keeping local/file/Tink/KMS-interface signers.
sed -i '/sigstore\/pkg\/signature\/kms\//d' pkg/signer/signer.go

%files
%doc CHANGELOG.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
