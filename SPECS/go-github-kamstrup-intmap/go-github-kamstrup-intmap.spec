# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           intmap
%define go_import_path  github.com/kamstrup/intmap

Name:           go-github-kamstrup-intmap
Version:        0.5.2
Release:        %autorelease
Summary:        Integer-keyed hash maps for Go
License:        BSD-2-Clause
URL:            https://github.com/kamstrup/intmap
#!RemoteAsset:  sha256:de5eacb3ef4623b1244831a92332c21cdb0098895860c942ad7be883c489e710
Source0:        https://github.com/kamstrup/intmap/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Intmap provides generic hash maps and sets specialized for integer keys.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
