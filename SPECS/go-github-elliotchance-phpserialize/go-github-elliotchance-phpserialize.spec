# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           phpserialize
%define go_import_path  github.com/elliotchance/phpserialize

Name:           go-github-elliotchance-phpserialize
Version:        1.4.0
Release:        %autorelease
Summary:        Go library for github.com/elliotchance/phpserialize
License:        MIT
URL:            https://github.com/elliotchance/phpserialize
#!RemoteAsset:  sha256:dcad01bcc00b7e0edd6c2f810e80c2e15fe513a1deeb01a74b9738a54eafa204
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/elliotchance/phpserialize.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
