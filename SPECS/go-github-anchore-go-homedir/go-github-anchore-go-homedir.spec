# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-homedir
%define go_import_path  github.com/anchore/go-homedir
%define commit_id       c29668562e4d24b51e62e4f614c27d75d390918a

Name:           go-github-anchore-go-homedir
Version:        0+git20250319.c296685
Release:        %autorelease
Summary:        Go library for github.com/anchore/go-homedir
License:        MIT
URL:            https://github.com/anchore/go-homedir
#!RemoteAsset:  sha256:d43c6149e1ca530970ea8c9402d32aa6b12f99ee9df40031007b38e6865efd54
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n go-homedir-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/anchore/go-homedir.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
