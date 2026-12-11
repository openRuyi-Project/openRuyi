# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-nfs-client
%define go_import_path  github.com/willscott/go-nfs-client
%define commit_id       435f28074572f7e858e23d0d583f8e883b67501a

Name:           go-github-willscott-go-nfs-client
Version:        0+git20261212.435f280
Release:        %autorelease
Summary:        NFS version 3 client for Go
License:        BSD-2-Clause
URL:            https://github.com/willscott/go-nfs-client
#!RemoteAsset:  sha256:7c4a9b29cb17492977bf30170e8fd848348392c2a26b3c9c53d2e874d189f604
Source0:        https://github.com/willscott/go-nfs-client/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# nfs: supply the intended values to formatted diagnostics
Patch2000:      2000-correct-formatted-diagnostics.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/rasky/go-xdr)

Provides:       go(%{go_import_path}) = %{version}

%description
This library provides NFS version 3 and mount protocol clients for
accessing files on network filesystem servers.

%files
%doc README.md
%license LICENSE_BSD-2.txt NOTICE.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
