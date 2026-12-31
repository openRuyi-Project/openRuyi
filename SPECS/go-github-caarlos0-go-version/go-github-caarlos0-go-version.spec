# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-version
%define go_import_path  github.com/caarlos0/go-version

Name:           go-github-caarlos0-go-version
Version:        0.2.2
Release:        %autorelease
Summary:        Build version formatting for Go programs
License:        MIT
URL:            https://github.com/caarlos0/go-version
#!RemoteAsset:  sha256:26238bb1e3a4e81dc416ec463f4f830cc8fa86877758338ce399edbe11bdb3f8
Source0:        https://github.com/caarlos0/go-version/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package formats program version information from build metadata.

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
