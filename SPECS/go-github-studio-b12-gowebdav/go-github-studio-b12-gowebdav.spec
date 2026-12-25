# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gowebdav
%define go_import_path  github.com/studio-b12/gowebdav

Name:           go-github-studio-b12-gowebdav
Version:        0.13.0
Release:        %autorelease
Summary:        WebDAV client for Go
License:        BSD-3-Clause
URL:            https://github.com/studio-b12/gowebdav
#!RemoteAsset:  sha256:eb5993643e0a23f16e6cf0c4f2fed6409688ca9204481f03d9f2c3a19756f756
Source0:        https://github.com/studio-b12/gowebdav/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/net)

Provides:       go(%{go_import_path}) = %{version}

%description
Gowebdav provides WebDAV file and directory operations with HTTP
authentication support.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
