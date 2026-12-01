# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-netrc
%define go_import_path  github.com/bgentry/go-netrc
%define commit_id       9fd32a8b3d3d3f9d43c341bfe098430e07609480

Name:           go-github-bgentry-go-netrc
Version:        0+git20140422.9fd32a8
Release:        %autorelease
Summary:        Go library for github.com/bgentry/go-netrc
License:        MIT
URL:            https://github.com/bgentry/go-netrc
#!RemoteAsset:  sha256:20c6c34f1d9b7db1aebce99d4e784feab832f96c855970df4fee96fd8d773c57
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n go-netrc-%{commit_id}
# netrc.go calls fmt.Errorf with a non-constant format string that triggers Go vet.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/bgentry/go-netrc.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
