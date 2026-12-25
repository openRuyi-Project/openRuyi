# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-putio
%define go_import_path  github.com/putdotio/go-putio/putio
%define commit_id       16d982cac2b8cbae19cc4dd129dacee91f8c1447

Name:           go-github-putdotio-go-putio
Version:        0+git20261212.16d982c
Release:        %autorelease
Summary:        Put.io API client for Go
License:        MIT
URL:            https://github.com/putdotio/go-putio
#!RemoteAsset:  sha256:e7f45dfd7959249844b140bb16520f7c524d3693fc222d796273e0322feccd3c
Source0:        https://github.com/putdotio/go-putio/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/oauth2)

Provides:       go(%{go_import_path}) = %{version}

%description
This library provides a Go client for the Put.io API, including files,
transfers, account information, and sharing operations.

%prep -a
# Package the complete putio module from this monorepo archive.
cp LICENSE putio/
cp README.md putio/
find . -maxdepth 1 -mindepth 1 -not -name putio -exec rm -rf {} +
shopt -s dotglob
mv putio/* .
rmdir putio

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
