# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-sync
%define go_import_path  github.com/anchore/go-sync
%define commit_id       add63db73ad10595109607bffad31ca0c9a72ee6

Name:           go-github-anchore-go-sync
Version:        0+git20250714.add63db
Release:        %autorelease
Summary:        Go library for github.com/anchore/go-sync
License:        Apache-2.0
URL:            https://github.com/anchore/go-sync
#!RemoteAsset:  sha256:9a8cf702f5705e3a03e0f64a74734b826b940f5cd6898728314a86665324d107
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n go-sync-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/sync)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/stretchr/testify)
Requires:       go(golang.org/x/sync)

%description
This package provides the Go library source for github.com/anchore/go-sync.

%files
%doc CONTRIBUTING.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
