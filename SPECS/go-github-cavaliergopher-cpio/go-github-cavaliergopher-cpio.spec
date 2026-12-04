# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           cpio
%define go_import_path  github.com/cavaliergopher/cpio

Name:           go-github-cavaliergopher-cpio
Version:        1.0.1
Release:        %autorelease
Summary:        Go library for reading and writing CPIO archives
License:        BSD-3-Clause
URL:            https://github.com/cavaliergopher/cpio
#!RemoteAsset:  sha256:a5e0965494fb79e50ea159151081ae023690435b4c9696068248052a9586993a
Source0:        https://github.com/cavaliergopher/cpio/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
github.com/cavaliergopher/cpio provides pure-Go support for reading and
writing CPIO archives.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
