# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yihong <yihong.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/Azure/azure-sdk-for-go

%global go_submodules %{expand:
github.com/Azure/azure-sdk-for-go/sdk/azcore 1.22.0
github.com/Azure/azure-sdk-for-go/sdk/azidentity 1.14.0
github.com/Azure/azure-sdk-for-go/sdk/data/aztables 1.4.1
github.com/Azure/azure-sdk-for-go/sdk/internal 1.12.0
github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/compute/armcompute/v5 5.7.0
github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/network/armnetwork/v4 4.3.0
github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/storage/armstorage 1.8.0
github.com/Azure/azure-sdk-for-go/sdk/security/keyvault/azsecrets 1.1.0
github.com/Azure/azure-sdk-for-go/sdk/security/keyvault/internal 1.0.1
github.com/Azure/azure-sdk-for-go/sdk/storage/azblob 1.6.1
github.com/Azure/azure-sdk-for-go/sdk/storage/azqueue 1.0.1
}

# %check leaves out live/recording-proxy and unbundled-testutil packages.
%global go_test_exclude_glob github.com/Azure/azure-sdk-for-go/sdk/azidentity github.com/Azure/azure-sdk-for-go/sdk/data/aztables github.com/Azure/azure-sdk-for-go/sdk/internal/recording github.com/Azure/azure-sdk-for-go/sdk/security/keyvault/azsecrets github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/compute/armcompute/v5 github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/compute/armcompute/v5/* github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/network/armnetwork/v4 github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/network/armnetwork/v4/* github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/storage/armstorage github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/storage/armstorage/* github.com/Azure/azure-sdk-for-go/sdk/storage/azblob github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/* github.com/Azure/azure-sdk-for-go/sdk/storage/azqueue github.com/Azure/azure-sdk-for-go/sdk/storage/azqueue/*
# Skip environment-sensitive tests: Go 1.27 jsontext error text in messaging,
# git-root lookup in perf, and Go version suffix (-X:nodwarf5) in telemetry.
%global go_test_flags_default -v -skip '^(TestCloudEventUnmarshalInvalidEvents|TestRecordingHTTPClient_Do|TestFormat)$'

Name:           go-github-azure-azure-sdk-for-go
Version:        20260615
Release:        %autorelease
Summary:        Go library sources for github.com/Azure/azure-sdk-for-go
License:        MIT
URL:            https://github.com/Azure/azure-sdk-for-go
# Module: github.com/Azure/azure-sdk-for-go/sdk/azcore@v1.22.0
#!RemoteAsset:  sha256:df94ae5d1b516886927962ee029be26832eb8d9ca6a81f14c568560c886387e0
Source0:        https://proxy.golang.org/github.com/!azure/azure-sdk-for-go/sdk/azcore/@v/v1.22.0.zip#/module-0-v1.22.0.zip
# Module: github.com/Azure/azure-sdk-for-go/sdk/azidentity@v1.14.0
#!RemoteAsset:  sha256:044868f3512461266db8282dde160e28cb465daf58b040349e13cc45f651a5d9
Source1:        https://proxy.golang.org/github.com/!azure/azure-sdk-for-go/sdk/azidentity/@v/v1.14.0.zip#/module-1-v1.14.0.zip
# Module: github.com/Azure/azure-sdk-for-go/sdk/data/aztables@v1.4.1
#!RemoteAsset:  sha256:1fb7b985e6bb3c2a50011239526b8dda8242238989fe781932c0edd38b19715b
Source2:        https://proxy.golang.org/github.com/!azure/azure-sdk-for-go/sdk/data/aztables/@v/v1.4.1.zip#/module-2-v1.4.1.zip
# Module: github.com/Azure/azure-sdk-for-go/sdk/internal@v1.12.0
#!RemoteAsset:  sha256:27800de3838500d4f3a0aaacea147fb49e0da3a7a6079a595c3e9d42df116ecf
Source3:        https://proxy.golang.org/github.com/!azure/azure-sdk-for-go/sdk/internal/@v/v1.12.0.zip#/module-3-v1.12.0.zip
# Module: github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/compute/armcompute/v5@v5.7.0
#!RemoteAsset:  sha256:9d338277e64ea2ab05a6afac41139e9b5492ceb4a0ff767010be1ec5a7e0cbbe
Source4:        https://proxy.golang.org/github.com/!azure/azure-sdk-for-go/sdk/resourcemanager/compute/armcompute/v5/@v/v5.7.0.zip#/module-4-v5.7.0.zip
# Module: github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/network/armnetwork/v4@v4.3.0
#!RemoteAsset:  sha256:e002f35fb0d7200d8cd31bc6b1e91e56400ddc3f50887e8795285268ac5bdaff
Source5:        https://proxy.golang.org/github.com/!azure/azure-sdk-for-go/sdk/resourcemanager/network/armnetwork/v4/@v/v4.3.0.zip#/module-5-v4.3.0.zip
# Module: github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/storage/armstorage@v1.8.0
#!RemoteAsset:  sha256:93946f41053a0f953b260781a4e0ebadc25c1f1609a18fa4d41f5eb18bc119cf
Source6:        https://proxy.golang.org/github.com/!azure/azure-sdk-for-go/sdk/resourcemanager/storage/armstorage/@v/v1.8.0.zip#/module-6-v1.8.0.zip
# Module: github.com/Azure/azure-sdk-for-go/sdk/security/keyvault/azsecrets@v1.1.0
#!RemoteAsset:  sha256:21960d89720cc51e8aae82ff165a9f4e009605f9ee2e5fe72fe29dff13a14187
Source7:        https://proxy.golang.org/github.com/!azure/azure-sdk-for-go/sdk/security/keyvault/azsecrets/@v/v1.1.0.zip#/module-7-v1.1.0.zip
# Module: github.com/Azure/azure-sdk-for-go/sdk/security/keyvault/internal@v1.0.1
#!RemoteAsset:  sha256:e1e4dab7cced4763e073e109e5360a7f566c6691cf3ef5e5e1fbd2812a356699
Source8:        https://proxy.golang.org/github.com/!azure/azure-sdk-for-go/sdk/security/keyvault/internal/@v/v1.0.1.zip#/module-8-v1.0.1.zip
# Module: github.com/Azure/azure-sdk-for-go/sdk/storage/azblob@v1.6.1
#!RemoteAsset:  sha256:233b4d0a264193b42a1fdec72a26cf030baed8e97df7a50a2710a4d0c65f0aba
Source9:        https://proxy.golang.org/github.com/!azure/azure-sdk-for-go/sdk/storage/azblob/@v/v1.6.1.zip#/module-9-v1.6.1.zip
# Module: github.com/Azure/azure-sdk-for-go/sdk/storage/azqueue@v1.0.1
#!RemoteAsset:  sha256:af49e04880cddfd519df3cdae2142f59a0e3f4b26a97a5613ebfd64a4dd174ad
Source10:        https://proxy.golang.org/github.com/!azure/azure-sdk-for-go/sdk/storage/azqueue/@v/v1.0.1.zip#/module-10-v1.0.1.zip

BuildArch:      noarch
BuildSystem:    golangmodules

# Upstream code does not pass the go vet checks that go test runs.
BuildOption(check):  -vet=off

BuildRequires:  go >= 1.25.0
BuildRequires:  go-rpm-macros >= 0.4
BuildRequires:  go(github.com/AzureAD/microsoft-authentication-library-for-go/apps/cache)
BuildRequires:  go(github.com/AzureAD/microsoft-authentication-library-for-go/apps/confidential)
BuildRequires:  go(github.com/AzureAD/microsoft-authentication-library-for-go/apps/errors)
BuildRequires:  go(github.com/AzureAD/microsoft-authentication-library-for-go/apps/managedidentity)
BuildRequires:  go(github.com/AzureAD/microsoft-authentication-library-for-go/apps/public)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(github.com/stretchr/testify/suite)
BuildRequires:  go(golang.org/x/crypto/pkcs12)
BuildRequires:  go(golang.org/x/net/http2)
BuildRequires:  go(golang.org/x/text/message)

# Keep the umbrella virtual provide used by existing openRuyi consumers.
Provides:       go(github.com/Azure/azure-sdk-for-go) = %{version}

Requires:       go(github.com/AzureAD/microsoft-authentication-library-for-go/apps/cache)
Requires:       go(github.com/AzureAD/microsoft-authentication-library-for-go/apps/confidential)
Requires:       go(github.com/AzureAD/microsoft-authentication-library-for-go/apps/errors)
Requires:       go(github.com/AzureAD/microsoft-authentication-library-for-go/apps/managedidentity)
Requires:       go(github.com/AzureAD/microsoft-authentication-library-for-go/apps/public)
Requires:       go(github.com/stretchr/testify/require)
Requires:       go(github.com/stretchr/testify/suite)
Requires:       go(golang.org/x/crypto/pkcs12)
Requires:       go(golang.org/x/net/http2)
Requires:       go(golang.org/x/text/message)

%description
Go library sources for the following independently versioned modules:
- github.com/Azure/azure-sdk-for-go/sdk/azcore v1.22.0
- github.com/Azure/azure-sdk-for-go/sdk/azidentity v1.14.0
- github.com/Azure/azure-sdk-for-go/sdk/data/aztables v1.4.1
- github.com/Azure/azure-sdk-for-go/sdk/internal v1.12.0
- github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/compute/armcompute/v5 v5.7.0
- github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/network/armnetwork/v4 v4.3.0
- github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/storage/armstorage v1.8.0
- github.com/Azure/azure-sdk-for-go/sdk/security/keyvault/azsecrets v1.1.0
- github.com/Azure/azure-sdk-for-go/sdk/security/keyvault/internal v1.0.1
- github.com/Azure/azure-sdk-for-go/sdk/storage/azblob v1.6.1
- github.com/Azure/azure-sdk-for-go/sdk/storage/azqueue v1.0.1

%files
%license _go_licenses/*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
