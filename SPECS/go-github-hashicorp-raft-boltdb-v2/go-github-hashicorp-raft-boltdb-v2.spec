# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           raft-boltdb
%define go_import_path  github.com/hashicorp/raft-boltdb/v2

Name:           go-github-hashicorp-raft-boltdb-v2
Version:        2.3.1
Release:        %autorelease
Summary:        BoltDB storage backend for HashiCorp Raft
License:        MPL-2.0
URL:            https://github.com/hashicorp/raft-boltdb
#!RemoteAsset:  sha256:5d09e63a39611ad146800b1844eb671b1b738d279e52315168187e425877bce4
Source0:        https://github.com/hashicorp/raft-boltdb/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/boltdb/bolt)
BuildRequires:  go(github.com/hashicorp/go-metrics)
BuildRequires:  go(github.com/hashicorp/go-msgpack)
BuildRequires:  go(github.com/hashicorp/go-msgpack/v2)
BuildRequires:  go(github.com/hashicorp/raft)
BuildRequires:  go(github.com/hashicorp/raft-boltdb)
BuildRequires:  go(go.etcd.io/bbolt)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/boltdb/bolt)
Requires:       go(github.com/hashicorp/go-metrics)
Requires:       go(github.com/hashicorp/go-msgpack)
Requires:       go(github.com/hashicorp/go-msgpack/v2)
Requires:       go(github.com/hashicorp/raft)
Requires:       go(go.etcd.io/bbolt)

%description
This package implements persistent Raft log and stable storage using
BoltDB-compatible databases.

%prep -a
# The independently versioned v2 module lives below the legacy root module.
cp LICENSE v2/LICENSE
find . -mindepth 1 -maxdepth 1 ! -name v2 -exec rm -rf {} +
shopt -s dotglob
mv v2/* .
rmdir v2

%check -p
# The local v2 directory otherwise shadows the legacy package in the second
# GOPATH root. Migration tests need both versions at their canonical paths.
mkdir -p %{_builddir}/go/src/github.com/hashicorp/raft-boltdb
cp -a %{go_sys_gopath}/github.com/hashicorp/raft-boltdb/. \
    %{_builddir}/go/src/github.com/hashicorp/raft-boltdb/

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
