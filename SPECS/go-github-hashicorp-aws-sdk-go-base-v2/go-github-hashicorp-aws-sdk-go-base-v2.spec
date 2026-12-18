# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           aws-sdk-go-base
%define go_import_path  github.com/hashicorp/aws-sdk-go-base/v2
# v2/awsv1shim is a separate nested module importing .../v2/awsv1shim/v2/tfawserr.
%define go_test_exclude_glob %{go_import_path}/v2/*

Name:           go-github-hashicorp-aws-sdk-go-base-v2
Version:        2.0.0~beta.72
Release:        %autorelease
Summary:        Go library for github.com/hashicorp/aws-sdk-go-base/v2
License:        MPL-2.0
URL:            https://github.com/hashicorp/aws-sdk-go-base
#!RemoteAsset:  sha256:ef7fc045a2bad2e97aecafe6f4897fcd4c3b142e2c7a3945c636295cd477c554
Source0:        %{url}/archive/refs/tags/v2.0.0-beta.72.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n aws-sdk-go-base-2.0.0-beta.72
# diag/diagnostics_test.go uses %q on ints; TestUserAgentProducts expects unsanitized GOEXPERIMENT colon in runtime.Version().
BuildOption(check):  -vet=off -skip '^TestUserAgentProducts$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/aws/aws-sdk-go)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/dynamodb)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/s3)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/sqs)
BuildRequires:  go(github.com/aws/smithy-go)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/hashicorp/go-cleanhttp)
BuildRequires:  go(github.com/hashicorp/go-hclog)
BuildRequires:  go(github.com/hashicorp/go-multierror)
BuildRequires:  go(github.com/hashicorp/terraform-plugin-log)
BuildRequires:  go(github.com/mitchellh/go-homedir)
BuildRequires:  go(go.opentelemetry.io/auto/sdk)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/github.com/aws/aws-sdk-go-v2/otelaws)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/text)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/aws/aws-sdk-go)
Requires:       go(github.com/aws/aws-sdk-go-v2)
Requires:       go(github.com/aws/aws-sdk-go-v2/service/dynamodb)
Requires:       go(github.com/aws/aws-sdk-go-v2/service/s3)
Requires:       go(github.com/aws/aws-sdk-go-v2/service/sqs)
Requires:       go(github.com/aws/smithy-go)
Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/hashicorp/go-cleanhttp)
Requires:       go(github.com/hashicorp/go-hclog)
Requires:       go(github.com/hashicorp/go-multierror)
Requires:       go(github.com/hashicorp/terraform-plugin-log)
Requires:       go(github.com/mitchellh/go-homedir)
Requires:       go(go.opentelemetry.io/auto/sdk)
Requires:       go(go.opentelemetry.io/contrib/instrumentation/github.com/aws/aws-sdk-go-v2/otelaws)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/text)

%description
This package provides the Go library source for github.com/hashicorp/aws-sdk-go-base/v2.

%files
%doc CHANGELOG.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
