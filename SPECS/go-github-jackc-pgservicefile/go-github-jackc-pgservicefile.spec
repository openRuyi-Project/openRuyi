# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           pgservicefile
%define go_import_path  github.com/jackc/pgservicefile
%define commit_id       091c0ba34f0a65a78ab8d0e313fde0695c0f7186

Name:           go-github-jackc-pgservicefile
Version:        0+git20261202.091c0ba34f0a
Release:        %autorelease
Summary:        Read PostgreSQL connection service files in Go
License:        MIT
URL:            https://github.com/jackc/pgservicefile
#!RemoteAsset:  sha256:6697d21c93468cb7552265b8064f53a4a83125aad2f2adf97598f4c8f8b5dd5c
Source0:        https://github.com/jackc/pgservicefile/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(%{go_import_path}) = %{version}

%description
pgservicefile reads PostgreSQL connection service files and resolves named
service definitions to their connection parameters.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
