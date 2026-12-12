# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           oci-go-sdk
%define go_import_path  github.com/oracle/oci-go-sdk/v65

Name:           go-github-oracle-oci-go-sdk-v65
Version:        65.127.0
Release:        %autorelease
Summary:        Oracle Cloud Infrastructure SDK for Go
License:        UPL-1.0 OR Apache-2.0
URL:            https://github.com/oracle/oci-go-sdk
#!RemoteAsset:  sha256:9271671e7f204077911f67464b3e713f295a4bbe73b2bfc835988d657f83cc3e
Source0:        https://github.com/oracle/oci-go-sdk/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Initialize multipart unit tests without cloud credentials.
Patch2000:      2000-use-offline-client-in-multipart-unit-tests.patch
# Test upload defaults without depending on OCI credentials.
Patch2001:      2001-use-offline-client-in-default-value-tests.patch
# Keep fake upload manager tests independent of account configuration.
Patch2002:      2002-initialize-offline-upload-manager-fixtures.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/ThalesGroup/crypto11)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/gofrs/flock)
BuildRequires:  go(github.com/kr/text)
BuildRequires:  go(github.com/miekg/pkcs11)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/rogpeppe/go-internal)
BuildRequires:  go(github.com/sony/gobreaker/v2)
BuildRequires:  go(github.com/stretchr/objx)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/mock)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(github.com/thales-e-security/pool)
BuildRequires:  go(github.com/youmark/pkcs8)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

%description
This SDK provides typed Go clients for Oracle Cloud Infrastructure
services, together with authentication and request handling utilities.

%prep -a
# Examples target live OCI services; retain helpers used by offline transfer tests.
find example -mindepth 1 -maxdepth 1 -not -name helpers -exec rm -rf {} +

%files
%doc README.md
%license LICENSE.txt NOTICE.txt THIRD_PARTY_LICENSES.txt THIRD_PARTY_LICENSES_DEV.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
