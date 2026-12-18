# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           cupaloy
%define go_import_path  github.com/bradleyjkemp/cupaloy/v2

Name:           go-github-bradleyjkemp-cupaloy-v2
Version:        2.8.0
Release:        %autorelease
Summary:        Go library for github.com/bradleyjkemp/cupaloy/v2
License:        MIT
URL:            https://github.com/bradleyjkemp/cupaloy
#!RemoteAsset:  sha256:cdf76c32628d366798f4893e380f5903f874f93b1f6831cac9f67e8d54942aee
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/davecgh/go-spew)
Requires:       go(github.com/pmezard/go-difflib)
Requires:       go(github.com/stretchr/testify)

%description
This package provides the Go library source for github.com/bradleyjkemp/cupaloy/v2.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
