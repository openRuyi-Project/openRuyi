# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-immutable-radix
%define go_import_path  github.com/hashicorp/go-immutable-radix/v2

Name:           go-github-hashicorp-go-immutable-radix-v2
Version:        2.1.0
Release:        %autorelease
Summary:        An immutable radix tree implementation in Golang
License:        MPL-2.0
URL:            https://github.com/hashicorp/go-immutable-radix
#!RemoteAsset:  sha256:b1bb5298511459b33d5c8013ac6cb93f3249d809f0a178d8b80496cd80987600
Source0:        https://github.com/hashicorp/go-immutable-radix/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/hashicorp/go-uuid)
BuildRequires:  go(github.com/hashicorp/golang-lru/v2)
BuildRequires:  go(golang.org/x/exp)

Requires:       go(github.com/hashicorp/go-uuid)
Requires:       go(github.com/hashicorp/golang-lru/v2)
Requires:       go(golang.org/x/exp)

%description
Provides the iradix package that implements an immutable radix tree
(http://en.wikipedia.org/wiki/Radix_tree). The package only provides a
single Tree implementation, optimized for sparse nodes.

As a radix tree, it provides the following:

 * O(k) operations. In many cases, this can be faster than a hash table
   since
   the hash function is an O(k) operation, and hash tables have very poor
   cache locality.
 * Minimum / Maximum value lookups
 * Ordered iteration

A tree supports using a transaction to batch multiple updates (insert,
delete) in a more efficient manner than performing each update one at a
time.

For a mutable variant, see go-radix (https://github.com/armon/go-radix).

%files
%license LICENSE*
%doc README*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
