# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           asciiset
%define go_import_path  github.com/elliotwutingfeng/asciiset
%define commit_id cfde2086bc579940dc376e086327f3c4a32736c3

Name:           go-github-elliotwutingfeng-asciiset
Version:        0+git20260129.cfde208
Release:        %autorelease
Summary:        ASCII character sets for Go
License:        BSD-3-Clause
URL:            https://github.com/elliotwutingfeng/asciiset
#!RemoteAsset:  sha256:cdf5cf704427800b188a637d31f3a12044ef350c3cc7558ed3351336fabdc1b4
Source0:        https://github.com/elliotwutingfeng/asciiset/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Asciiset provides compact ASCII character sets and membership operations.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
