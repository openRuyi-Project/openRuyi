# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gorm
%define go_import_path  gorm.io/gorm
# Exclude example/benchmark/fixture-only subtrees with external go.mod scopes.
%define go_test_exclude %{shrink:
    %{go_import_path}/tests
}
%define go_test_exclude_glob %{shrink:
    %{go_import_path}/tests/*
}

Name:           go-gorm-gorm
Version:        1.31.1
Release:        %autorelease
Summary:        Go library for gorm.io/gorm
License:        MIT
URL:            https://github.com/go-gorm/gorm
#!RemoteAsset:  sha256:03f353cf1c953a60102c8ec84cf550daf278b932acf3aed2b1e335909ceff65c
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/jinzhu/inflection)
BuildRequires:  go(github.com/jinzhu/now)
BuildRequires:  go(github.com/lib/pq)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(golang.org/x/text)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/jinzhu/inflection)
Requires:       go(github.com/jinzhu/now)
Requires:       go(golang.org/x/text)

%description
This package provides the Go library source for gorm.io/gorm.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
