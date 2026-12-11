# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gmsm
%define go_import_path  github.com/emmansun/gmsm

Name:           go-github-emmansun-gmsm
Version:        0.15.5
Release:        %autorelease
Summary:        Chinese cryptographic standards for Go
License:        MIT
URL:            https://github.com/emmansun/gmsm
#!RemoteAsset:  sha256:5446bdb3f0f5bf84047c9a5571204829c5707c70453266818b901626d58cbf98
Source0:        https://github.com/emmansun/gmsm/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# https://github.com/emmansun/gmsm/commit/71657b8d344a19792902820f378079974b8ca353
Patch1000:      1000-fix-test-input-width.patch
# https://github.com/emmansun/gmsm/commit/b70f6bb3749fc9303f72b53c8bc78fd97acb778f
Patch1001:      1001-compare-test-result-without-leading-zero-padding.patch
# smx509: update name formatting expectations for Go 1.27
Patch2000:      2000-update-pkix-name-expectations.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(%{go_import_path}) = %{version}

%description
GMSM implements SM2, SM3, SM4, SM9, and ZUC cryptographic algorithms
and related encoding and protocol utilities.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
