# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           goterm
%define go_import_path  github.com/buger/goterm

# The examples directory contains several main packages and is not unit-tested.
%define go_test_exclude_glob %{go_import_path}/examples*

Name:           go-github-buger-goterm
Version:        1.0.4
Release:        %autorelease
Summary:        This library provides basic building blocks for building advanced console UIs
License:        MIT
URL:            https://github.com/buger/goterm
#!RemoteAsset:  sha256:9fd8bc9480373eb01706f81f9402887d22a3afd269a7a77e1d85fbe8d6f600af
Source0:        https://github.com/buger/goterm/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/sys)

Provides:       go(github.com/buger/goterm) = %{version}

Requires:       go(golang.org/x/sys)

%description
Terminal manipulation library and interactive console widgets for Go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
