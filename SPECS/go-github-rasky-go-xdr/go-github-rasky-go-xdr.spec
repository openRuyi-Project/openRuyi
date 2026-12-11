# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-xdr
%define go_import_path  github.com/rasky/go-xdr
%define commit_id       1a41d1a06c93bf8a0e0385be3847a277bb793187

Name:           go-github-rasky-go-xdr
Version:        0+git20261212.1a41d1a
Release:        %autorelease
Summary:        External Data Representation encoding for Go
License:        ISC
URL:            https://github.com/rasky/go-xdr
#!RemoteAsset:  sha256:8624b16ecd0817fb795173c00adf459f65946e5e2b512e93ac6f09d47d51f093
Source0:        https://github.com/rasky/go-xdr/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# tests: exercise the current XDR fork
Patch2000:      2000-test-the-current-xdr-fork.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This library encodes and decodes Go values using the External Data
Representation format used by RPC and network filesystem protocols.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
