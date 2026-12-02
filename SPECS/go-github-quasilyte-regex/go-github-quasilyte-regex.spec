# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           regex
%define go_import_path  github.com/quasilyte/regex/syntax
%define commit_id       b3f0c404a7278362659382cf50fc41506bb4160c

Name:           go-github-quasilyte-regex
Version:        0+git20261202.b3f0c404a727
Release:        %autorelease
Summary:        Regular expression syntax trees for Go
License:        MIT
URL:            https://github.com/quasilyte/regex
#!RemoteAsset:  sha256:a1c50ff63b0ec9b091727724a6029b19e60adf317d90581c3affe47e0450fe3c
Source0:        https://github.com/quasilyte/regex/archive/%{commit_id}.tar.gz#/%{_name}-%{commit_id}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/quasilyte/regex/syntax) = %{version}

%description
This package provides a regular expression parser and abstract syntax
trees for Go source analysis tools.

%prep -a
# syntax is the repository's sole Go module; retain its complete source.
cp -a syntax/. .
rm -rf syntax

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
