# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           raft-boltdb
%define go_import_path  github.com/hashicorp/raft-boltdb
%define commit_id       2a80828627023c0835e68f992ea082a26508037b

Name:           go-github-hashicorp-raft-boltdb
Version:        0+git20230125.2a80828
Release:        %autorelease
Summary:        Legacy BoltDB backend for HashiCorp Raft
License:        MPL-2.0
URL:            https://github.com/hashicorp/raft-boltdb
#!RemoteAsset:  sha256:40a773bd8e6332214273adf9431c1914cb9ad65a0e57c513881363ade5839293
Source0:        https://github.com/hashicorp/raft-boltdb/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/armon/go-metrics)
BuildRequires:  go(github.com/boltdb/bolt)
BuildRequires:  go(github.com/hashicorp/go-msgpack)
BuildRequires:  go(github.com/hashicorp/raft)
BuildRequires:  go(go.etcd.io/bbolt)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/armon/go-metrics)
Requires:       go(github.com/boltdb/bolt)
Requires:       go(github.com/hashicorp/go-msgpack)
Requires:       go(github.com/hashicorp/raft)
Requires:       go(go.etcd.io/bbolt)

%description
This package implements persistent Raft log and stable storage with
the original BoltDB backend.

%prep -a
# The independently versioned v2 module is packaged separately.
rm -rf v2

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
