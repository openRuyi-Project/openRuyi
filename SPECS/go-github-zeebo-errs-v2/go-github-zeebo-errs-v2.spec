# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           errs
%define go_import_path  github.com/zeebo/errs/v2

Name:           go-github-zeebo-errs-v2
Version:        2.0.5
Release:        %autorelease
Summary:        Contextual error handling for Go
License:        MIT
URL:            https://github.com/zeebo/errs
#!RemoteAsset:  sha256:0d8890f2f8ac436fb4d201338cc4281088d1f1758f5bf4e382196b03d0f67849
Source0:        https://github.com/zeebo/errs/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/zeebo/assert)

Provides:       go(%{go_import_path}) = %{version}

%description
Errs provides error classes, wrapping, grouping, and contextual
information for Go applications.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
