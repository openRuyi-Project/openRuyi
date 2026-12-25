# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-expect
%define go_import_path  github.com/Netflix/go-expect
%define commit_id       73e0943537d2ba88bdf3f6acec79ca2de1d059df

Name:           go-github-netflix-go-expect
Version:        0+git20261128.73e0943
Release:        %autorelease
Summary:        Expect-like terminal automation interface for Go
License:        Apache-2.0
URL:            https://github.com/Netflix/go-expect
#!RemoteAsset:  sha256:b2b755ef83cab60daeaca3d2d6765d541850699637e97042bc8a88bd0b0ed83c
Source0:        https://github.com/Netflix/go-expect/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/creack/pty)
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/creack/pty)

%description
go-expect provides an expect-like interface in Go for driving interactive
terminal programs by matching output and sending input over pseudoterminals.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
