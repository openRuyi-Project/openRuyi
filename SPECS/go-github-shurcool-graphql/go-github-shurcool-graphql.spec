# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           graphql
%define go_import_path  github.com/shurcooL/graphql
%define commit_id       ed46e5a4646634fc16cb07c3b8db389542cc8847

Name:           go-github-shurcool-graphql
Version:        0+git20261128.ed46e5a
Release:        %autorelease
Summary:        GraphQL client library for Go
License:        MIT
URL:            https://github.com/shurcooL/graphql
#!RemoteAsset:  sha256:e757059edf2ace19d074cc96c4aefe82967f7ab575cc6c555bf0b7b0f4c9617b
Source0:        https://github.com/shurcooL/graphql/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Package graphql provides a GraphQL client implementation for executing queries
and mutations defined via Go struct tags.

%prep -a
# Remove example directory that imports unshipped github.com/graph-gophers/graphql-go.
rm -rf example

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
