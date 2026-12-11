# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-minisign
%define go_import_path  github.com/jedisct1/go-minisign

Name:           go-github-jedisct1-go-minisign
Version:        0.2.7
Release:        %autorelease
Summary:        Go library to create and verify Minisign signatures
License:        MIT
URL:            https://github.com/jedisct1/go-minisign
#!RemoteAsset:  sha256:5bec12ffbd81e3802e5b8f4a7e54903aec383beee9217492cb68cbe6108db317
Source0:        https://github.com/jedisct1/go-minisign/archive/%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/crypto)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(golang.org/x/crypto)

%description
go-minisign is a Go library for verifying and creating Minisign cryptographic
signatures and public keys.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
