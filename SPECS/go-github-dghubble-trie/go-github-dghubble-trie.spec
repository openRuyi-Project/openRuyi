# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           trie
%define go_import_path  github.com/dghubble/trie

Name:           go-github-dghubble-trie
Version:        0.1.0
Release:        %autorelease
Summary:        Go library for github.com/dghubble/trie
License:        MIT
URL:            https://github.com/dghubble/trie
#!RemoteAsset:  sha256:bff9d91f3ffb18fe8a1c5c053e095ac22956c41cdf19193a6c318e6b5adc585c
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/dghubble/trie.

%files
%doc CHANGES.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
