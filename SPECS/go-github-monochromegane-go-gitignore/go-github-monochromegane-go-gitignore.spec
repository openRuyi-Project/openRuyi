# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-gitignore
%define go_import_path  github.com/monochromegane/go-gitignore
%define commit_id       205db1a8cc001de79230472da52edde4974df734

Name:           go-github-monochromegane-go-gitignore
Version:        0+git20261129.205db1a
Release:        %autorelease
Summary:        Fast gitignore matching library for Go
License:        MIT
URL:            https://github.com/monochromegane/go-gitignore
#!RemoteAsset:  sha256:797a3802dafa4323dd8784524d7256920563f281cc412dcbf7e6b2dcc632cb50
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/monochromegane/go-gitignore) = %{version}

%description
go-gitignore implements gitignore pattern parsing and fast directory-tree
matching algorithms for Go applications.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
