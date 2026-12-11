# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tree
%define go_import_path  github.com/a8m/tree
%define commit_id       2c8764a5f17ebabd0763b255c2ab948db99230a2

Name:           go-github-a8m-tree
Version:        0+git20261212.2c8764a
Release:        %autorelease
Summary:        Directory tree traversal and rendering for Go
License:        MIT
URL:            https://github.com/a8m/tree
#!RemoteAsset:  sha256:bbd5ec2fac5a6ffb377edf98088367095915d928a140bd8afd7d01551a1a8478
Source0:        https://github.com/a8m/tree/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Print strings literally and satisfy the current Go printf analyzer.
Patch2000:      2000-print-dynamic-strings-literally.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This library walks directory hierarchies and renders tree-shaped listings.
It supports filtering, sorting, and configurable output formatting.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
