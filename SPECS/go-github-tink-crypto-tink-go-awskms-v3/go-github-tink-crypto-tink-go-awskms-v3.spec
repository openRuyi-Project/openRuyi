# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tink-go-awskms
%define go_import_path  github.com/tink-crypto/tink-go-awskms/v3

Name:           go-github-tink-crypto-tink-go-awskms-v3
Version:        3.0.0
Release:        %autorelease
Summary:        AWS KMS v2 integration for Tink in Go
License:        Apache-2.0
URL:            https://github.com/tink-crypto/tink-go-awskms
#!RemoteAsset:  sha256:36be6fd919da0c5b3a83131f6d2e1b7cd0f2880e303dcaeb866100dfb9bcd181
Source0:        https://github.com/tink-crypto/tink-go-awskms/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/aws/aws-sdk-go-v2)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/config)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/credentials)
BuildRequires:  go(github.com/aws/smithy-go)
BuildRequires:  go(github.com/tink-crypto/tink-go/v2)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/aws/aws-sdk-go-v2)
Requires:       go(github.com/aws/aws-sdk-go-v2/config)
Requires:       go(github.com/aws/aws-sdk-go-v2/credentials)
Requires:       go(github.com/aws/smithy-go)
Requires:       go(github.com/tink-crypto/tink-go/v2)

%description
github.com/tink-crypto/tink-go-awskms/v3 provides AWS Key Management Service
(AWS SDK for Go v2) integration for Tink in Go.

%prep -a
# Promote the v3 submodule to root while keeping top-level license and testdata.
rm -rf docs go.mod go.sum integration kokoro
mv v3/go.mod v3/go.sum v3/integration .
rmdir v3
# Remove live AWS KMS network integration test; keep offline fakeawskms unit tests.
rm -f integration/awskms/aws_kms_integration_test.go
sed -i 's|filepath.Join("../../..", filename)|filepath.Join("../..", filename)|' integration/awskms/aws_kms_client_test.go

%install -a
rm -rf %{buildroot}%{go_sys_gopath}/%{go_import_path}/testdata

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
