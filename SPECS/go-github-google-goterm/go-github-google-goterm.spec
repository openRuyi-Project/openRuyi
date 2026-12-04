# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           goterm
%define go_import_path  github.com/google/goterm
%define commit_id 555d40f16ae2fad8b4429d18d5cb777e75e5a9dc

Name:           go-github-google-goterm
Version:        0+git20200907.555d40f
Release:        %autorelease
Summary:        Terminal interaction utilities for Go
License:        BSD-3-Clause
URL:            https://github.com/google/goterm
#!RemoteAsset:  sha256:7becae0a9112f568df89c0c9b0016862b2575397f91ca6ef78511f441f4d2897
Source0:        https://github.com/google/goterm/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Goterm provides terminal control and terminal I/O utilities.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
