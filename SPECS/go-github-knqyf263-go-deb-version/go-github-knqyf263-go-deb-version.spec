# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-deb-version
%define go_import_path  github.com/knqyf263/go-deb-version
%define commit_id       6f4aee6ccd23ac99bc42d410aa85fa407b8f7ef4

Name:           go-github-knqyf263-go-deb-version
Version:        0+git20241115.6f4aee6
Release:        %autorelease
Summary:        Go library for github.com/knqyf263/go-deb-version
License:        MIT
URL:            https://github.com/knqyf263/go-deb-version
#!RemoteAsset:  sha256:868bc04cd1500f3e7e5ec5ba158dd1f4d3a5f2515739cb5265a1e045b4bee315
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n go-deb-version-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/knqyf263/go-deb-version.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
