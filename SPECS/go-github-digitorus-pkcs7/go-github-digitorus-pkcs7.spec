# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           pkcs7
%define go_import_path  github.com/digitorus/pkcs7
%define commit_id       d678ea5ea03f5082f77429188f8d18f47b976b6e

Name:           go-github-digitorus-pkcs7
Version:        0+git20261128.d678ea5
Release:        %autorelease
Summary:        PKCS#7 and CMS parsing and generation library for Go
License:        MIT
URL:            https://github.com/digitorus/pkcs7
#!RemoteAsset:  sha256:ad09d27d7f43c874a9a5a52af0176d61e3eadaf407a5071b068743aaddbb95bc
Source0:        https://github.com/digitorus/pkcs7/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
digitorus/pkcs7 implements parsing and creation of PKCS#7 / Cryptographic
Message Syntax (CMS) signed and enveloped data structures in Go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
