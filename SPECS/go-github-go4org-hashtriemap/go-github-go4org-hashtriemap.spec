# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           hashtriemap
%define go_import_path  github.com/go4org/hashtriemap
%define commit_id 44e5305f85d91e7a3e747533c5c710c087988d13

Name:           go-github-go4org-hashtriemap
Version:        0+git20260925.44e5305
Release:        %autorelease
Summary:        Concurrent hash-trie map for Go
License:        BSD-3-Clause
URL:            https://github.com/go4org/hashtriemap
#!RemoteAsset:  sha256:79de796f52e96e05f0ec7c339f69c083de49d3666cfc565f1ca023779eabd263
Source0:        https://github.com/go4org/hashtriemap/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Hashtriemap implements a concurrent generic map using a hash trie.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
