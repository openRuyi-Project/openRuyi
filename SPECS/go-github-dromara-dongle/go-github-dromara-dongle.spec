# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           dongle
%define go_import_path  github.com/dromara/dongle

Name:           go-github-dromara-dongle
Version:        1.0.1
Release:        %autorelease
Summary:        Encoding and cryptography utilities for Go
License:        MIT
URL:            https://github.com/dromara/dongle
#!RemoteAsset:  sha256:2e4b896e0b69ec8109868cf3dc032579be51d60b14ffca2f8050e185b20f5c5a
Source0:        https://github.com/dromara/dongle/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# morse: preserve literal error text
Patch2000:      2000-format-literal-morse-error.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/emmansun/gmsm)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(golang.org/x/crypto)

Provides:       go(%{go_import_path}) = %{version}

%description
Dongle provides Go interfaces for encoding, decoding, hashing, symmetric
encryption, and asymmetric cryptographic operations.

%files
%doc README.cn.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
