# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/hashicorp/go-secure-stdlib

%global go_submodules %{expand:
github.com/hashicorp/go-secure-stdlib/awsutil 0.3.0
github.com/hashicorp/go-secure-stdlib/parseutil 0.2.0
github.com/hashicorp/go-secure-stdlib/strutil 0.1.2
}

# %check leaves out the tests of these packages.
%global go_test_exclude github.com/hashicorp/go-secure-stdlib/parseutil

Name:           go-github-hashicorp-go-secure-stdlib
Version:        0.3.0
Release:        %autorelease
Summary:        Go library sources for github.com/hashicorp/go-secure-stdlib
License:        MPL-2.0
URL:            https://github.com/hashicorp/go-secure-stdlib
# Module: github.com/hashicorp/go-secure-stdlib/awsutil@v0.3.0
#!RemoteAsset:  sha256:530afad01659037af8f05f30a9efa96cf5ea7ac4ef3bfcf5e783e98ecf867b33
Source0:        https://proxy.golang.org/github.com/hashicorp/go-secure-stdlib/awsutil/@v/v0.3.0.zip#/module-0-v0.3.0.zip
# Module: github.com/hashicorp/go-secure-stdlib/parseutil@v0.2.0
#!RemoteAsset:  sha256:715aecec5d925467704774d3ab4bd3c4eead5ddb525a4bceb06c6f1e697ddba8
Source1:        https://proxy.golang.org/github.com/hashicorp/go-secure-stdlib/parseutil/@v/v0.2.0.zip#/module-1-v0.2.0.zip
# Module: github.com/hashicorp/go-secure-stdlib/strutil@v0.1.2
#!RemoteAsset:  sha256:8070c67bc97e15488b99b172ddb6631412dca0fcb8cea90e37fe55d95e1af00a
Source2:        https://proxy.golang.org/github.com/hashicorp/go-secure-stdlib/strutil/@v/v0.1.2.zip#/module-2-v0.1.2.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.20
BuildRequires:  go-rpm-macros >= 0.4
BuildRequires:  go(github.com/aws/aws-sdk-go/aws)
BuildRequires:  go(github.com/aws/aws-sdk-go/aws/awserr)
BuildRequires:  go(github.com/aws/aws-sdk-go/aws/credentials)
BuildRequires:  go(github.com/aws/aws-sdk-go/aws/credentials/stscreds)
BuildRequires:  go(github.com/aws/aws-sdk-go/aws/defaults)
BuildRequires:  go(github.com/aws/aws-sdk-go/aws/ec2metadata)
BuildRequires:  go(github.com/aws/aws-sdk-go/aws/endpoints)
BuildRequires:  go(github.com/aws/aws-sdk-go/aws/request)
BuildRequires:  go(github.com/aws/aws-sdk-go/aws/session)
BuildRequires:  go(github.com/aws/aws-sdk-go/service/iam)
BuildRequires:  go(github.com/aws/aws-sdk-go/service/iam/iamiface)
BuildRequires:  go(github.com/aws/aws-sdk-go/service/sts)
BuildRequires:  go(github.com/aws/aws-sdk-go/service/sts/stsiface)
BuildRequires:  go(github.com/hashicorp/errwrap)
BuildRequires:  go(github.com/hashicorp/go-cleanhttp)
BuildRequires:  go(github.com/hashicorp/go-hclog)
BuildRequires:  go(github.com/hashicorp/go-multierror)
BuildRequires:  go(github.com/hashicorp/go-sockaddr)
BuildRequires:  go(github.com/mitchellh/mapstructure)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/ryanuber/go-glob)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)

Requires:       go(github.com/aws/aws-sdk-go/aws)
Requires:       go(github.com/aws/aws-sdk-go/aws/credentials)
Requires:       go(github.com/aws/aws-sdk-go/aws/credentials/stscreds)
Requires:       go(github.com/aws/aws-sdk-go/aws/defaults)
Requires:       go(github.com/aws/aws-sdk-go/aws/ec2metadata)
Requires:       go(github.com/aws/aws-sdk-go/aws/endpoints)
Requires:       go(github.com/aws/aws-sdk-go/aws/request)
Requires:       go(github.com/aws/aws-sdk-go/aws/session)
Requires:       go(github.com/aws/aws-sdk-go/service/iam)
Requires:       go(github.com/aws/aws-sdk-go/service/iam/iamiface)
Requires:       go(github.com/aws/aws-sdk-go/service/sts)
Requires:       go(github.com/aws/aws-sdk-go/service/sts/stsiface)
Requires:       go(github.com/hashicorp/errwrap)
Requires:       go(github.com/hashicorp/go-cleanhttp)
Requires:       go(github.com/hashicorp/go-hclog)
Requires:       go(github.com/hashicorp/go-multierror)
Requires:       go(github.com/hashicorp/go-sockaddr)
Requires:       go(github.com/mitchellh/mapstructure)
Requires:       go(github.com/pkg/errors)
Requires:       go(github.com/ryanuber/go-glob)

%description
Go library sources for the following independently versioned modules:
- github.com/hashicorp/go-secure-stdlib/awsutil v0.3.0
- github.com/hashicorp/go-secure-stdlib/parseutil v0.2.0
- github.com/hashicorp/go-secure-stdlib/strutil v0.1.2

%files
%license _go_licenses/*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
