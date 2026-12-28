# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/Azure/azure-kusto-go

%global go_submodules %{expand:
github.com/Azure/azure-kusto-go/azkustodata 1.2.4
github.com/Azure/azure-kusto-go/azkustoingest 1.2.4
}

# %check leaves out the tests of these packages.
%global go_test_exclude github.com/Azure/azure-kusto-go/azkustodata github.com/Azure/azure-kusto-go/azkustodata/test/etoe

Name:           go-github-azure-azure-kusto-go
Version:        1.2.4
Release:        %autorelease
Summary:        Go library sources for github.com/Azure/azure-kusto-go
License:        MIT
URL:            https://github.com/Azure/azure-kusto-go
# Module: github.com/Azure/azure-kusto-go/azkustodata@v1.2.4
#!RemoteAsset:  sha256:2b2ed8a1639aa20320e05409c8723fda957ff4f7c640c9ea313c9d87c70ae4fb
Source0:        https://proxy.golang.org/github.com/!azure/azure-kusto-go/azkustodata/@v/v1.2.4.zip#/module-0-v1.2.4.zip
# Module: github.com/Azure/azure-kusto-go/azkustoingest@v1.2.4
#!RemoteAsset:  sha256:5e3b20af72abbe273ef70761a0818529769301ed839d1cba669af23a7c348675
Source1:        https://proxy.golang.org/github.com/!azure/azure-kusto-go/azkustoingest/@v/v1.2.4.zip#/module-1-v1.2.4.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.25.0
BuildRequires:  go-rpm-macros >= 0.4
BuildRequires:  go(github.com/Azure/azure-sdk-for-go/sdk/azcore)
BuildRequires:  go(github.com/Azure/azure-sdk-for-go/sdk/azcore/policy)
BuildRequires:  go(github.com/Azure/azure-sdk-for-go/sdk/azidentity)
BuildRequires:  go(github.com/Azure/azure-sdk-for-go/sdk/data/aztables)
BuildRequires:  go(github.com/Azure/azure-sdk-for-go/sdk/storage/azblob)
BuildRequires:  go(github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/blob)
BuildRequires:  go(github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/service)
BuildRequires:  go(github.com/Azure/azure-sdk-for-go/sdk/storage/azqueue)
BuildRequires:  go(github.com/cenkalti/backoff/v4)
BuildRequires:  go(github.com/gofrs/uuid)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/kylelemons/godebug/pretty)
BuildRequires:  go(github.com/samber/lo)
BuildRequires:  go(github.com/shopspring/decimal)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(go.uber.org/goleak)

Requires:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore)
Requires:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/policy)
Requires:       go(github.com/Azure/azure-sdk-for-go/sdk/azidentity)
Requires:       go(github.com/Azure/azure-sdk-for-go/sdk/data/aztables)
Requires:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/azblob)
Requires:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/blob)
Requires:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/service)
Requires:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/azqueue)
Requires:       go(github.com/cenkalti/backoff/v4)
Requires:       go(github.com/gofrs/uuid)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/kylelemons/godebug/pretty)
Requires:       go(github.com/samber/lo)
Requires:       go(github.com/shopspring/decimal)

%description
Go library sources for the following independently versioned modules:
- github.com/Azure/azure-kusto-go/azkustodata v1.2.4
- github.com/Azure/azure-kusto-go/azkustoingest v1.2.4

%files
%license _go_licenses/*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
