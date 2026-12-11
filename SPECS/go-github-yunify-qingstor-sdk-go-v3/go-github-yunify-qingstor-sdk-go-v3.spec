# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           qingstor-sdk-go
%define go_import_path  github.com/yunify/qingstor-sdk-go/v3

Name:           go-github-yunify-qingstor-sdk-go-v3
Version:        3.2.0
Release:        %autorelease
Summary:        QingStor SDK for Go
License:        Apache-2.0
URL:            https://github.com/yunify/qingstor-sdk-go
#!RemoteAsset:  sha256:4c5607e9d0058d3b2c6bf40ed9f263d13f58da1f16f2d6370af7aa6d4edfe108
Source0:        https://github.com/yunify/qingstor-sdk-go/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# logger: format the invalid-level message once
Patch2000:      2000-format-invalid-log-level.patch
# Log rendered request messages literally.
Patch2001:      2001-log-messages-literally-qingstor.patch

BuildRequires:  go
BuildRequires:  tzdata
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/pengsrc/go-shared)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(gopkg.in/yaml.v2)

Provides:       go(%{go_import_path}) = %{version}

%description
This SDK provides Go clients for QingStor object storage, including
bucket administration, object transfers, and request signing.

%prep -a
# The BDD integration harness requires a live QingStor account and bucket.
rm -rf test

%files
%doc README.md README_zh-CN.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
