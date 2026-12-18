# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gabs
%define go_import_path  github.com/Jeffail/gabs
%define commit_id       2a3aa15961d5fee6047b8151b67ac2f08ba2c48c

Name:           go-github-jeffail-gabs
Version:        0+git20261212.2a3aa15
Release:        %autorelease
Summary:        Dynamic JSON manipulation for Go
License:        MIT
URL:            https://github.com/Jeffail/gabs
#!RemoteAsset:  sha256:4fe7581091551c8320ff74f60392942e71b615bf9e50e3b7b1c3e60d01e1a0d2
Source0:        https://github.com/Jeffail/gabs/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Gabs wraps Go's JSON values with helpers for traversing, modifying,
and serializing dynamically structured documents.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
