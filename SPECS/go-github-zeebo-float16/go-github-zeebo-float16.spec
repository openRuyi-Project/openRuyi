# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           float16
%define go_import_path  github.com/zeebo/float16

Name:           go-github-zeebo-float16
Version:        0.1.0
Release:        %autorelease
Summary:        Half-precision floating-point values for Go
License:        Apache-2.0
URL:            https://github.com/zeebo/float16
#!RemoteAsset:  sha256:7a787c1f87707d8ed52ba25773fb9c1b2d48637ce1ffd9715bf340866b13eed9
Source0:        https://github.com/zeebo/float16/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package converts between half-precision floating-point values
and Go floating-point types.

%files
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
