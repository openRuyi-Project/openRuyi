# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           pkgload
%define go_import_path  github.com/go-toolsmith/pkgload

Name:           go-github-go-toolsmith-pkgload
Version:        1.2.2
Release:        %autorelease
Summary:        Load and classify Go source packages
License:        MIT
URL:            https://github.com/go-toolsmith/pkgload
#!RemoteAsset:  sha256:42d95327f7ae32af71c172ebc628cde436a562283969a6959da21310f761cc76
Source0:        https://github.com/go-toolsmith/pkgload/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Test fixture import paths differ between module and GOPATH modes.
Patch2000:      2000-handle-gopath-testdata-paths.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)

Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description
Pkgload groups loaded Go packages into source, internal test, external
test, and generated test-binary units.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
