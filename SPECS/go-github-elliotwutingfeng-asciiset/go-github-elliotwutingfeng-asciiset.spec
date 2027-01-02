# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           asciiset
%define go_import_path  github.com/elliotwutingfeng/asciiset
%define commit_id       51bbb787efab9758bb395cbc3a84c61f1b3286b4

Name:           go-github-elliotwutingfeng-asciiset
Version:        0+git20230602.51bbb78
Release:        %autorelease
Summary:        Go library for github.com/elliotwutingfeng/asciiset
License:        BSD-3-Clause
URL:            https://github.com/elliotwutingfeng/asciiset
#!RemoteAsset:  sha256:650dc34f6a43044cc0838be29ceaa4dbde7ca2f2debdf04ba1e446f816523d03
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n asciiset-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/elliotwutingfeng/asciiset.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
