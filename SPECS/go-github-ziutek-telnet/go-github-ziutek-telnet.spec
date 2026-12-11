# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           telnet
%define go_import_path  github.com/ziutek/telnet
%define commit_id c3b780dc415b28894076b4ec975ea3ea69e3980f

Name:           go-github-ziutek-telnet
Version:        0+git20180329.c3b780d
Release:        %autorelease
Summary:        Telnet client support for Go
License:        BSD-3-Clause
URL:            https://github.com/ziutek/telnet
#!RemoteAsset:  sha256:35aa9d3b298ed9f1e70b0523c1c2b952ff8f6d03c7594589431dfc15b53f0448
Source0:        https://github.com/ziutek/telnet/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides Telnet connections with command negotiation and
buffered terminal I/O.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
