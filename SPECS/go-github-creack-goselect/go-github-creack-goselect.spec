# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           goselect
%define go_import_path  github.com/creack/goselect

Name:           go-github-creack-goselect
Version:        0.1.2
Release:        %autorelease
Summary:        Select system call helpers for Go
License:        MIT
URL:            https://github.com/creack/goselect
#!RemoteAsset:  sha256:ca13d87a2bc62ec12b90606ed1738c32be924d2153a9c4a5c7cd3ea999559f6f
Source0:        %{url}/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Goselect wraps file descriptor sets and the select system call for Go.

%prep -a
# Upstream examples and demonstration commands are separate from the library.
rm -rf example

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
