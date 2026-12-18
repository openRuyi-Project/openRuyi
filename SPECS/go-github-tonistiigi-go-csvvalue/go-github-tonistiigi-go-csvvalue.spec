# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-csvvalue
%define go_import_path  github.com/tonistiigi/go-csvvalue
%define commit_id 030d3b2625d0ae73babf789e079c07ae2c9940b4

Name:           go-github-tonistiigi-go-csvvalue
Version:        0+git20240814.030d3b2
Release:        %autorelease
Summary:        Provides an efficient parser for a single line CSV value
License:        MIT
URL:            https://github.com/tonistiigi/go-csvvalue
#!RemoteAsset:  sha256:0e9321698da7e1216a854e80d21b5e47f097efa08bd38d30377d87ef69aee48d
Source0:        https://github.com/tonistiigi/go-csvvalue/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/tonistiigi/go-csvvalue) = %{version}

%description
Go library for parsing CSV values.

%files
%doc readme.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
