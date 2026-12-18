# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           iso9660
%define go_import_path  github.com/kdomanski/iso9660

Name:           go-github-kdomanski-iso9660
Version:        0.4.0
Release:        %autorelease
Summary:        ISO 9660 filesystem support for Go
License:        BSD-2-Clause
URL:            https://github.com/kdomanski/iso9660
#!RemoteAsset:  sha256:43c6b0631fc014d00bf669ea011ca7c4893a409617d70d8c84c792f6e7c3c074
Source0:        https://github.com/kdomanski/iso9660/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(%{go_import_path}) = %{version}

%description
This package reads and creates ISO 9660 filesystem images.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
