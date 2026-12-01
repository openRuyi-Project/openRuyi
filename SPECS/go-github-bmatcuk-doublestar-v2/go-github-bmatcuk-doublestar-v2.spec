# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           doublestar
%define go_import_path  github.com/bmatcuk/doublestar/v2
# examples/ is a sample binary outside the library whose fmt.Printf fails Go vet.
%define go_test_exclude %{go_import_path}/examples

Name:           go-github-bmatcuk-doublestar-v2
Version:        2.0.4
Release:        %autorelease
Summary:        Go library for github.com/bmatcuk/doublestar/v2
License:        MIT
URL:            https://github.com/bmatcuk/doublestar
#!RemoteAsset:  sha256:a0af73addd077c5cea527c6f431b2dcb369077301c8cf4cec3315b384a2c45ad
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/bmatcuk/doublestar/v2.

%prep -a
# Go 1.24+ stdlib path.Match("a[", "a") returns ErrBadPattern while doublestar/v2 returns nil;
# keep testing doublestar's own v2 contract for case #57 without skipping all of TestMatch.
sed -i 's/{"a\[", "a", false, nil, true, false}/{"a[", "a", false, nil, false, false}/' doublestar_test.go

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
