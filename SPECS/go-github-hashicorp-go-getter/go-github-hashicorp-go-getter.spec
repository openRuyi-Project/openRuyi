# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-getter
%define go_import_path  github.com/hashicorp/go-getter

Name:           go-github-hashicorp-go-getter
Version:        1.8.6
Release:        %autorelease
Summary:        Go library for github.com/hashicorp/go-getter
License:        MPL-2.0
URL:            https://github.com/hashicorp/go-getter
#!RemoteAsset:  sha256:a39e81e493cf64862b52c2bb6b49336d7730d12979d1f3d265aa0ca1a916e8ed
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Skip live GCS/S3/releases.hashicorp.com network and credential tests in offline %check.
BuildOption(check):  -skip '^TestGCSGetter|^TestS3Getter|^TestHttpGetter_http2server$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(cloud.google.com/go/storage)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2)
BuildRequires:  go(github.com/bgentry/go-netrc)
BuildRequires:  go(github.com/cheggaaa/pb)
BuildRequires:  go(github.com/hashicorp/aws-sdk-go-base/v2)
BuildRequires:  go(github.com/hashicorp/go-cleanhttp)
BuildRequires:  go(github.com/hashicorp/go-version)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/mitchellh/go-homedir)
BuildRequires:  go(github.com/ulikunitz/xz)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(google.golang.org/api)
BuildRequires:  go(google.golang.org/api/iterator)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(cloud.google.com/go/storage)
Requires:       go(github.com/aws/aws-sdk-go-v2)
Requires:       go(github.com/bgentry/go-netrc)
Requires:       go(github.com/cheggaaa/pb)
Requires:       go(github.com/hashicorp/aws-sdk-go-base/v2)
Requires:       go(github.com/hashicorp/go-cleanhttp)
Requires:       go(github.com/hashicorp/go-version)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/mitchellh/go-homedir)
Requires:       go(github.com/ulikunitz/xz)
Requires:       go(golang.org/x/oauth2)
Requires:       go(golang.org/x/sys)
Requires:       go(google.golang.org/api)
Requires:       go(google.golang.org/api/iterator)

%description
This package provides the Go library source for github.com/hashicorp/go-getter.

%files
%doc CHANGELOG.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
