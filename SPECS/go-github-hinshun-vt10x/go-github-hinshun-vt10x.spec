# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           vt10x
%define go_import_path  github.com/hinshun/vt10x
%define commit_id       820417d04eecba13c2cbab106bbacb1edc8e2e98

Name:           go-github-hinshun-vt10x
Version:        0+git20261128.820417d
Release:        %autorelease
Summary:        VT10x terminal emulation backend for Go
License:        MIT
URL:            https://github.com/hinshun/vt10x
#!RemoteAsset:  sha256:27c4a0487382151c2e78b48b4685f86690d5fbefc2f3da290352dce6d5a51704
Source0:        https://github.com/hinshun/vt10x/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
vt10x is a VT10x terminal emulation backend for Go suitable for terminal
multiplexing and terminal UI testing.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
