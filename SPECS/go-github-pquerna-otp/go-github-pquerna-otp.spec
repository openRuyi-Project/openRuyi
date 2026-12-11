# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           otp
%define go_import_path  github.com/pquerna/otp

Name:           go-github-pquerna-otp
Version:        1.5.0
Release:        %autorelease
Summary:        One-time password utilities for Go
License:        Apache-2.0
URL:            https://github.com/pquerna/otp
#!RemoteAsset:  sha256:2a7ea5baad4a15095bba2be39dddafd4b38c7b392476db3a761e78bb929a97e6
Source0:        https://github.com/pquerna/otp/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/boombuler/barcode)
BuildRequires:  go(github.com/gokyle/twofactor)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)

Provides:       go(%{go_import_path}) = %{version}

%description
This package implements HMAC-based and time-based one-time passwords,
including key generation, validation, and QR code provisioning.

%files
%doc README.md
%license LICENSE NOTICE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
