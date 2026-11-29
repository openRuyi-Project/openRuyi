# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tink-go-gcpkms
%define go_import_path  github.com/tink-crypto/tink-go-gcpkms/v2

Name:           go-github-tink-crypto-tink-go-gcpkms-v2
Version:        2.4.0
Release:        %autorelease
Summary:        Google Cloud KMS integration for Tink in Go
License:        Apache-2.0
URL:            https://github.com/tink-crypto/tink-go-gcpkms
#!RemoteAsset:  sha256:fe8a7d1d51d90fc41763dbdd20154aaae13cea773438e612eeb46d3d3107fdcb
Source0:        https://github.com/tink-crypto/tink-go-gcpkms/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(cloud.google.com/go)
BuildRequires:  go(cloud.google.com/go/auth)
BuildRequires:  go(cloud.google.com/go/iam)
BuildRequires:  go(cloud.google.com/go/longrunning)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/googleapis/gax-go/v2)
BuildRequires:  go(github.com/tink-crypto/tink-go/v2)
BuildRequires:  go(google.golang.org/api)
BuildRequires:  go(google.golang.org/genproto)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(cloud.google.com/go)
Requires:       go(cloud.google.com/go/auth)
Requires:       go(cloud.google.com/go/iam)
Requires:       go(cloud.google.com/go/longrunning)
Requires:       go(github.com/googleapis/gax-go/v2)
Requires:       go(github.com/tink-crypto/tink-go/v2)
Requires:       go(google.golang.org/api)
Requires:       go(google.golang.org/genproto)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)

%description
github.com/tink-crypto/tink-go-gcpkms/v2 provides Google Cloud Key Management
Service integration for Tink in Go.

%prep -a
# Remove CI scripts and live GCP KMS network integration test; keep all HTTP/gRPC mock unit tests.
rm -rf docs kokoro testdata integration/gcpkms/gcp_kms_integration_test.go
# Adapt gRPC mock server tests to pre-alias genproto by using kmspb gRPC symbols directly.
sed -i \
    -e '/google\.golang\.org\/genproto\/googleapis\/cloud\/kms\/v1/d' \
    -e 's/kmspbgrpc\./kmspb./g' \
    integration/gcpkms/gcp_kms_grpc_aead_test.go \
    integration/gcpkms/mock_kms_test.go

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
