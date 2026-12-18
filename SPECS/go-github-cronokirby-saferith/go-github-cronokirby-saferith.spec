# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           saferith
%define go_import_path  github.com/cronokirby/saferith
%define commit_id       1f11f94ce4880e030f853dcdd85d7f115626f00b

Name:           go-github-cronokirby-saferith
Version:        0+git20261212.1f11f94
Release:        %autorelease
Summary:        Constant-time arbitrary-precision arithmetic for Go
License:        MIT AND BSD-3-Clause
URL:            https://github.com/cronokirby/saferith
#!RemoteAsset:  sha256:83ac3ac04ba4f132dc99866365dfac45ceda547c482acd1627c99c66bdf4a8d3
Source0:        https://github.com/cronokirby/saferith/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Saferith implements arbitrary-precision arithmetic with constant-time
operations intended for cryptographic applications.

%files
%doc README.md
%license LICENSE LICENSE_go
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
