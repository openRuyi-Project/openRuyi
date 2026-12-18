# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           sgzip
%define go_import_path  github.com/buengese/sgzip

Name:           go-github-buengese-sgzip
Version:        0.1.1
Release:        %autorelease
Summary:        Seekable gzip compression for Go
License:        MIT AND BSD-3-Clause
URL:            https://github.com/buengese/sgzip
#!RemoteAsset:  sha256:d312897cfb2d0350cd828d72d8d477141fdd658bdfd727d7813a80c0e9ceaf47
Source0:        https://github.com/buengese/sgzip/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/klauspost/compress)

Provides:       go(%{go_import_path}) = %{version}

%description
Sgzip provides gzip streams with indexed blocks for seeking and random
access while retaining compatibility with gzip readers.

%files
%license GO_LICENSE LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
