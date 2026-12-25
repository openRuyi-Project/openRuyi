# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-xsd-validate
%define go_import_path  github.com/terminalstatic/go-xsd-validate
# Exclude example/benchmark/fixture-only subtrees with external go.mod scopes.
%define go_test_exclude %{shrink:
    %{go_import_path}/examples
}
%define go_test_exclude_glob %{shrink:
    %{go_import_path}/examples/*
}

Name:           go-github-terminalstatic-go-xsd-validate
Version:        0.1.6
Release:        %autorelease
Summary:        Go library for github.com/terminalstatic/go-xsd-validate
License:        MIT
URL:            https://github.com/terminalstatic/go-xsd-validate
#!RemoteAsset:  sha256:0be4c15a2268834a0fe83dbd2fe9b9d575d61fcdadbefb4300551e94130d2c01
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  pkgconfig(libxml-2.0)

Provides:       go(%{go_import_path}) = %{version}

Requires:       pkgconfig(libxml-2.0)

%description
This package provides the Go library source for github.com/terminalstatic/go-xsd-validate.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
