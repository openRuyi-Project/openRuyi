# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           readline
%define go_import_path  github.com/bettercap/readline
%define commit_id       655e48bcb7bfa86c1485215bbf84289521a2f5ac

Name:           go-github-bettercap-readline
Version:        0+git20261202.655e48bcb7bf
Release:        %autorelease
Summary:        Interactive line editing library for Go
License:        MIT
URL:            https://github.com/bettercap/readline
#!RemoteAsset:  sha256:98eb4ccf0103017a34bdcdc385d067e059ac52948d036519ff3381aee505c6cf
Source0:        https://github.com/bettercap/readline/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/chzyer/test)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(golang.org/x/sys)

%description
This fork of readline provides interactive line editing, history,
completion and terminal handling for Go applications. It includes the
complete public library and its tests.

%prep -a
# Demonstrations import the original chzyer module and a password-score library.
rm -rf example

%files
%doc README.md CHANGELOG.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
