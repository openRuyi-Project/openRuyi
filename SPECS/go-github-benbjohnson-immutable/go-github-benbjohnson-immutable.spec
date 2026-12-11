# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           immutable
%define go_import_path  github.com/benbjohnson/immutable

Name:           go-github-benbjohnson-immutable
Version:        0.4.3
Release:        %autorelease
Summary:        Immutable collection types for Go
License:        MIT
URL:            https://github.com/benbjohnson/immutable
#!RemoteAsset:  sha256:0a6bcf4b91711c55bde8d4a04332e900657177db59aa4341eb8c26f690dfb163
Source0:        https://github.com/benbjohnson/immutable/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/exp)

Provides:       go(github.com/benbjohnson/immutable) = %{version}

Requires:       go(golang.org/x/exp)

%description
This library provides immutable lists, maps and sorted maps for Go.
Updates share unchanged data with earlier versions of a collection.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
