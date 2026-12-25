# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           mwc
%define go_import_path  github.com/zeebo/mwc

Name:           go-github-zeebo-mwc
Version:        0.0.7
Release:        %autorelease
Summary:        Multiply-with-carry random number generation for Go
License:        CC0-1.0
URL:            https://github.com/zeebo/mwc
#!RemoteAsset:  sha256:913e333030d94f14eccc43e4b793a77aad083aa6ce0974dc60e1baee57d703d0
Source0:        https://github.com/zeebo/mwc/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/zeebo/assert)

Provides:       go(%{go_import_path}) = %{version}

%description
This package implements multiply-with-carry pseudorandom number
generators for Go applications.

%files
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
