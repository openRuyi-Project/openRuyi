# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           eme
%define go_import_path  github.com/rfjakob/eme

Name:           go-github-rfjakob-eme
Version:        1.2.0
Release:        %autorelease
Summary:        EME wide-block encryption for Go
License:        MIT
URL:            https://github.com/rfjakob/eme
#!RemoteAsset:  sha256:9ced484152ab31de5c2db050322b6e816ef7424888d7b9188c5ca5420aa576bc
Source0:        https://github.com/rfjakob/eme/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package implements the Encrypt-Mix-Encrypt wide-block encryption
mode, using a block cipher to encrypt variable-length blocks.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
