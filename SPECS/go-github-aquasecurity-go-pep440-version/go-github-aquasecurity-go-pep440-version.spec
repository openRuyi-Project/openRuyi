# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-pep440-version
%define go_import_path  github.com/aquasecurity/go-pep440-version

Name:           go-github-aquasecurity-go-pep440-version
Version:        0.0.1
Release:        %autorelease
Summary:        Go library for github.com/aquasecurity/go-pep440-version
License:        Apache-2.0
URL:            https://github.com/aquasecurity/go-pep440-version
#!RemoteAsset:  sha256:33aa2b2aaa295949c2fdca92473a5cab8c414a2cf3319de20e7c5e0da4da202f
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/aquasecurity/go-version)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/xerrors)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/aquasecurity/go-version)
Requires:       go(github.com/stretchr/testify)
Requires:       go(golang.org/x/xerrors)

%description
This package provides the Go library source for github.com/aquasecurity/go-pep440-version.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
