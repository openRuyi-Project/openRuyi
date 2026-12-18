# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-apk-version
%define go_import_path  github.com/knqyf263/go-apk-version
%define commit_id       041fdbb8563f839c2d5ed1fd380a697803ecdee1

Name:           go-github-knqyf263-go-apk-version
Version:        0+git20200609.041fdbb
Release:        %autorelease
Summary:        Go library for github.com/knqyf263/go-apk-version
License:        Apache-2.0
URL:            https://github.com/knqyf263/go-apk-version
#!RemoteAsset:  sha256:46ceb9870ecdae355cbad75b9e97d576f60b60a702872dc81887da6ecae5cfb1
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n go-apk-version-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/stretchr/testify)

%description
This package provides the Go library source for github.com/knqyf263/go-apk-version.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
