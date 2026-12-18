# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           extsort
%define go_import_path  github.com/lanrat/extsort

Name:           go-github-lanrat-extsort
Version:        1.5.0
Release:        %autorelease
Summary:        External sorting library for Go
License:        Apache-2.0
URL:            https://github.com/lanrat/extsort
#!RemoteAsset:  sha256:8f35acb68f361afe9e8a46ba746f26629f93392506fed1cfce4d7068026718d3
Source0:        https://github.com/lanrat/extsort/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/sync/errgroup)

Provides:       go(%{go_import_path}) = %{version}

%description
Extsort sorts data sets larger than memory by combining in-memory sorting
with temporary files. Its channel-based interfaces support strings and
custom records.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
