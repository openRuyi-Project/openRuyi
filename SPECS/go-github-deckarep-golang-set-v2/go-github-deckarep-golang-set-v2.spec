# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           golang-set
%define go_import_path  github.com/deckarep/golang-set/v2

Name:           go-github-deckarep-golang-set-v2
Version:        2.8.0
Release:        %autorelease
Summary:        Generic set collections for Go
License:        MIT
URL:            https://github.com/deckarep/golang-set
#!RemoteAsset:  sha256:501a3d473053d1127fd84dda7b1b8e5c687da996ec180b68e8b81805488e6cf7
Source0:        https://github.com/deckarep/golang-set/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Correct the string-key test fixtures while retaining Go vet.
Patch2000:      2000-use-string-keys-in-string-tests.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/deckarep/golang-set/v2) = %{version}

%description
golang-set provides generic set collections with thread-safe and
non-thread-safe implementations, set operations, and iterators.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
