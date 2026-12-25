# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-cpe
%define go_import_path  github.com/umisama/go-cpe
%define commit_id       cdd6c3c28a23b6ba6516e45cd2fe62c29eb8fed8

Name:           go-github-umisama-go-cpe
Version:        0+git20190323.cdd6c3c
Release:        %autorelease
Summary:        Go library for github.com/umisama/go-cpe
License:        MIT
URL:            https://github.com/umisama/go-cpe
#!RemoteAsset:  sha256:7e5836ccfe2f23c3f24f9b07e6e703f9c7534a487f123cd7127edf174486b3de
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n go-cpe-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify/assert)

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/umisama/go-cpe.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
