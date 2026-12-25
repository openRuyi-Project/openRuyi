# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           pcg
%define go_import_path  github.com/zeebo/pcg

Name:           go-github-zeebo-pcg
Version:        1.0.1
Release:        %autorelease
Summary:        PCG random number generation for Go
License:        CC0-1.0
URL:            https://github.com/zeebo/pcg
#!RemoteAsset:  sha256:200dadedb81875c652bb439604d7ba4e25e88bd88640e4de708b1e0616d6992e
Source0:        https://github.com/zeebo/pcg/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/zeebo/assert)

Provides:       go(%{go_import_path}) = %{version}

%description
This package implements PCG pseudorandom number generators and helpers
for generating integers and floating-point values.

%files
%doc README.txt
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
