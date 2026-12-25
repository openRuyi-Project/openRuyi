# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           scsu
%define go_import_path  github.com/dop251/scsu
%define commit_id       84ac88021d000ca25243b9f3b534f2f7e72c910d

Name:           go-github-dop251-scsu
Version:        0+git20261212.84ac880
Release:        %autorelease
Summary:        Standard Compression Scheme for Unicode for Go
License:        MIT
URL:            https://github.com/dop251/scsu
#!RemoteAsset:  sha256:db529c51d235448b72d999957b99cf91295c43da7ad89bb7a3d0b71a680b3afc
Source0:        https://github.com/dop251/scsu/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package implements the Standard Compression Scheme for Unicode
(SCSU), providing a decoder and encoder for compact Unicode text.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
