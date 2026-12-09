# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           speakeasy
%define go_import_path  github.com/bgentry/speakeasy

Name:           go-github-bgentry-speakeasy
Version:        0.2.0
Release:        %autorelease
Summary:        cross-platform Golang helpers for reading password input without cgo
License:        MIT AND Apache-2.0
URL:            https://github.com/bgentry/speakeasy
#!RemoteAsset:  sha256:74e77600c72f78fce03f1d06f2a75e899e66f2dec41ca3e239d25d560ec782c9
Source0:        https://github.com/bgentry/speakeasy/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

%description
This package provides cross-platform Go (#golang) helpers for taking
user
input from the terminal while not echoing the input back (similar to
getpasswd). The package uses syscalls to avoid any dependence on cgo,
and is therefore compatible with cross-compiling.

%files
%license LICENSE*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
