# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           base58
%define go_import_path  github.com/mr-tron/base58

Name:           go-github-mr-tron-base58
Version:        1.2.0
Release:        %autorelease
Summary:        Go library for github.com/mr-tron/base58
License:        MIT
URL:            https://github.com/mr-tron/base58
#!RemoteAsset:  sha256:be5de3591ed05d08ec2d31bd98e255a45fecb735c615fe4e46036f8be26070a8
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/mr-tron/base58.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
