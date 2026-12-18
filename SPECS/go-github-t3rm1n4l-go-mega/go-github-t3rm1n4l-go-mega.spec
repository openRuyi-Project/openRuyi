# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-mega
%define go_import_path  github.com/t3rm1n4l/go-mega
%define commit_id       c6acd6a5bd041dbec42aa4e0f650dc2ea82d2857

Name:           go-github-t3rm1n4l-go-mega
Version:        0+git20261212.c6acd6a
Release:        %autorelease
Summary:        MEGA cloud storage client for Go
License:        MIT
URL:            https://github.com/t3rm1n4l/go-mega
#!RemoteAsset:  sha256:3e6e02b1099c4f944ba1f7aa07490dd70b86cbe3cc20b64878d68066023189b7
Source0:        https://github.com/t3rm1n4l/go-mega/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/crypto)

Provides:       go(%{go_import_path}) = %{version}

%description
This library implements MEGA account authentication, encrypted file
transfers, and remote file management.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
