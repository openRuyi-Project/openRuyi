# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           jwt-go
%define go_import_path  github.com/dgrijalva/jwt-go/v4

Name:           go-github-dgrijalva-jwt-go-v4
Version:        4.0.0~preview1
Release:        %autorelease
Summary:        Go library for github.com/dgrijalva/jwt-go/v4
License:        MIT
URL:            https://github.com/dgrijalva/jwt-go
#!RemoteAsset:  sha256:e315a35cabc7fb31e33089e5e81566639b9374323f9bc2f7bc5bc15035798730
Source0:        %{url}/archive/refs/tags/v4.0.0-preview1.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n jwt-go-4.0.0-preview1

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/xerrors)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(golang.org/x/xerrors)

%description
This package provides the Go library source for github.com/dgrijalva/jwt-go/v4.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
