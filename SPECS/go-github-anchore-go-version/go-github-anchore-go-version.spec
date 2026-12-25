# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-version
%define go_import_path  github.com/anchore/go-version
%define commit_id       51efa5b487c4c3de116adf163ae53b2a72feaf88

Name:           go-github-anchore-go-version
Version:        1.2.2~0.git20210903.51efa5b
Release:        %autorelease
Summary:        Go library for github.com/anchore/go-version
License:        MPL-2.0
URL:            https://github.com/anchore/go-version
#!RemoteAsset:  sha256:523ac7c437104e03b886500ed88263f17019d0f89c15dae3719da180db948903
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n go-version-%{commit_id}
# version.go calls fmt.Fprintf with a non-constant format string that triggers Go vet.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/anchore/go-version.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
