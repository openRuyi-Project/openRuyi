# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           whirlpool
%define go_import_path  github.com/jzelinskie/whirlpool
%define commit_id       0675e54bb004a465b226b483b0d67d445fb27baa

Name:           go-github-jzelinskie-whirlpool
Version:        0+git20261212.0675e54
Release:        %autorelease
Summary:        Whirlpool cryptographic hash implementation for Go
License:        BSD-3-Clause
URL:            https://github.com/jzelinskie/whirlpool
#!RemoteAsset:  sha256:39af825f2f29d0feb1d29ae93dd50fc7f5b556da42356652cd19cabb555b745f
Source0:        https://github.com/jzelinskie/whirlpool/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package implements the Whirlpool cryptographic hash algorithm using
the interfaces provided by Go's standard hash package.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
