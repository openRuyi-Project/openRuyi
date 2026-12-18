# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-struct-converter
%define go_import_path  github.com/anchore/go-struct-converter

Name:           go-github-anchore-go-struct-converter
Version:        0.1.0
Release:        %autorelease
Summary:        Go library for github.com/anchore/go-struct-converter
License:        Apache-2.0
URL:            https://github.com/anchore/go-struct-converter
#!RemoteAsset:  sha256:8135d0f36e617f7a0e43bb52e21095df900be07f65a215dbf90ef4ba68b32a2c
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/anchore/go-struct-converter.

%files
%doc CONTRIBUTING.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
