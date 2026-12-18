# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-presenter
%define go_import_path  github.com/wagoodman/go-presenter
%define commit_id       f9c01afc824b51eaae31436f5d035b91fab100b7

Name:           go-github-wagoodman-go-presenter
Version:        0+git20211015.f9c01af
Release:        %autorelease
Summary:        Go library for github.com/wagoodman/go-presenter
License:        Apache-2.0
URL:            https://github.com/wagoodman/go-presenter
#!RemoteAsset:  sha256:97a8128bcccf05d108f7bd9d35878ac0d1a51322aafa234511e98b66707580c1
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n go-presenter-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/wagoodman/go-presenter.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
