# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           mem
%define go_import_path  go4.org/mem
%define commit_id ae6ca99447456a153ad78be0c333af5596598bdd

Name:           go-go4-mem
Version:        0+git20240501.ae6ca99
Release:        %autorelease
Summary:        Read-only byte views for Go
License:        Apache-2.0
URL:            https://github.com/go4org/mem
#!RemoteAsset:  sha256:5cd7d256fc75b2bec725f59f1ff2e02933abfb787d5861609f03bdbd3c69e81a
Source0:        https://github.com/go4org/mem/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Mem provides immutable views of strings and byte slices without copying
the underlying data.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
