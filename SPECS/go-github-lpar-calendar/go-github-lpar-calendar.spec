# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           calendar
%define go_import_path  github.com/lpar/calendar

Name:           go-github-lpar-calendar
Version:        0.2.0
Release:        %autorelease
Summary:        Calendar date and clock time types for Go
License:        BSD-3-Clause
URL:            https://github.com/lpar/calendar
#!RemoteAsset:  sha256:61666dd91c95da31ec38d6053c53376aa0828c6a48242ad0ec85a61eb0c99647
Source0:        https://github.com/lpar/calendar/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Calendar provides date-only and time-only values, including nullable
variants and JSON and SQL conversion support.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
