# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           defaults
%define go_import_path  github.com/creasty/defaults

Name:           go-github-creasty-defaults
Version:        1.8.0
Release:        %autorelease
Summary:        Default values for Go structures
License:        MIT
URL:            https://github.com/creasty/defaults
#!RemoteAsset:  sha256:ac72e457023e257052746092b9212ae94b3c71596d97fc3d2629a7c2eb5a405a
Source0:        https://github.com/creasty/defaults/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Defaults initializes zero-valued Go structure fields using default values
declared in field tags, including nested structures and collections.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
