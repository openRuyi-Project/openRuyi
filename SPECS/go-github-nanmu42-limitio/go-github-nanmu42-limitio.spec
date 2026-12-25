# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           limitio
%define go_import_path  github.com/nanmu42/limitio

Name:           go-github-nanmu42-limitio
Version:        1.0.0
Release:        %autorelease
Summary:        Bounded input and output for Go
License:        MIT
URL:            https://github.com/nanmu42/limitio
#!RemoteAsset:  sha256:53a5e30788e5fcd837bdbd132f97b94411a900f4048b9a3edc59ca892eb46d0d
Source0:        https://github.com/nanmu42/limitio/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Limitio provides readers and writers with configurable byte limits.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
