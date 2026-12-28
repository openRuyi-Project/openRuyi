# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           magic
%define go_import_path  github.com/deitch/magic
%define commit_id       c67ab88f10cb7323bd698f7fe7fb0c41f3af4da5

Name:           go-github-deitch-magic
Version:        0+git20240306.c67ab88
Release:        %autorelease
Summary:        Go library for github.com/deitch/magic
License:        Apache-2.0
URL:            https://github.com/deitch/magic
#!RemoteAsset:  sha256:6037d9f517c6b7a68b2699cefeb00b9e8edb1e5109a6152b41f592efe41c9aa5
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n magic-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/uuid)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/google/uuid)

%description
This package provides the Go library source for github.com/deitch/magic.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
