# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-nfs
%define go_import_path  github.com/willscott/go-nfs

Name:           go-github-willscott-go-nfs
Version:        0.1.0
Release:        %autorelease
Summary:        NFS version 3 server library for Go
License:        Apache-2.0
URL:            https://github.com/willscott/go-nfs
#!RemoteAsset:  sha256:49901aac928aeba7bdbdf01f70cdaed3b2a7ca7cf928c72da2ea58e9fece5b02
Source0:        https://github.com/willscott/go-nfs/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/cyphar/filepath-securejoin)
BuildRequires:  go(github.com/go-git/go-billy/v5)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/hashicorp/golang-lru/v2)
BuildRequires:  go(github.com/rasky/go-xdr)
BuildRequires:  go(github.com/willscott/go-nfs-client)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/sys/unix)

Provides:       go(%{go_import_path}) = %{version}

%description
This library implements the NFS version 3 protocol, with filesystem
interfaces for read-only and writable network file servers.

%prep -a
# Demonstration servers are not part of the library API.
rm -rf example

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
