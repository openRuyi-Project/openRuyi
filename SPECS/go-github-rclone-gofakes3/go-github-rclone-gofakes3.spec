# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gofakes3
%define go_import_path  github.com/rclone/gofakes3

Name:           go-github-rclone-gofakes3
Version:        0.0.12
Release:        %autorelease
Summary:        S3-compatible HTTP server library for Go
License:        MIT
URL:            https://github.com/rclone/gofakes3
#!RemoteAsset:  sha256:26b13202c34f4eada5d05d87c126606964392d1299afa65e3fede0a871f446f8
Source0:        https://github.com/rclone/gofakes3/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/aws/aws-sdk-go-v2)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/aws/protocol/eventstream)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/credentials)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/internal/configsources)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/internal/endpoints/v2)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/internal/v4a)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/internal/accept-encoding)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/internal/checksum)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/internal/presigned-url)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/internal/s3shared)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/s3)
BuildRequires:  go(github.com/aws/smithy-go)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/minio/xxml)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/ryszard/goskiplist)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

%description
GoFakeS3 implements an S3-compatible HTTP service backed by configurable
storage implementations for applications and tests.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
