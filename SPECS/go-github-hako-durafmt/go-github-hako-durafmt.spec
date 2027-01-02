# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           durafmt
%define go_import_path  github.com/hako/durafmt
%define commit_id       5c1018a4e16b9db6718f25e524de025b1fc67303

Name:           go-github-hako-durafmt
Version:        0+git20210608.5c1018a
Release:        %autorelease
Summary:        Go library for github.com/hako/durafmt
License:        MIT
URL:            https://github.com/hako/durafmt
#!RemoteAsset:  sha256:2ebd3df1571cd2cb95bbec129e27c0b93038835063e2be2acbad93414c100de7
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n durafmt-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/hako/durafmt.

%files
%doc CONTRIBUTING.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
