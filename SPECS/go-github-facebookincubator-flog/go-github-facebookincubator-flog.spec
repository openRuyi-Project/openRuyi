# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           flog
%define go_import_path  github.com/facebookincubator/flog
%define commit_id       d2511d0ce33cbeb5601f3576ebece6e56f53d097

Name:           go-github-facebookincubator-flog
Version:        0+git20190930.d2511d0
Release:        %autorelease
Summary:        Go library for github.com/facebookincubator/flog
License:        Apache-2.0
URL:            https://github.com/facebookincubator/flog
#!RemoteAsset:  sha256:e29111da5755f4f63e0b92a1d093eaba2114c7bc5f715ddf47a2632d87343891
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n flog-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/facebookincubator/flog.

%files
%doc CONTRIBUTING.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
