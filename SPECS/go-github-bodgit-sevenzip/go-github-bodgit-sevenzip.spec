# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           sevenzip
%define go_import_path  github.com/bodgit/sevenzip

Name:           go-github-bodgit-sevenzip
Version:        1.6.1
Release:        %autorelease
Summary:        Go library for github.com/bodgit/sevenzip
License:        BSD-3-Clause
URL:            https://github.com/bodgit/sevenzip
#!RemoteAsset:  sha256:5812c107a1244cde2f53fe514fbc37ca75c85009598164fc75697ea9147dc88a
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/andybalholm/brotli)
BuildRequires:  go(github.com/bodgit/plumbing)
BuildRequires:  go(github.com/bodgit/windows)
BuildRequires:  go(github.com/hashicorp/golang-lru/v2)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/pierrec/lz4/v4)
BuildRequires:  go(github.com/spf13/afero)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/ulikunitz/xz)
BuildRequires:  go(go4.org)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/text)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/andybalholm/brotli)
Requires:       go(github.com/bodgit/plumbing)
Requires:       go(github.com/bodgit/windows)
Requires:       go(github.com/hashicorp/golang-lru/v2)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/pierrec/lz4/v4)
Requires:       go(github.com/spf13/afero)
Requires:       go(github.com/stretchr/testify)
Requires:       go(github.com/ulikunitz/xz)
Requires:       go(go4.org)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/text)

%description
This package provides the Go library source for github.com/bodgit/sevenzip.

%install -a
# Remove binary test fixtures from shipped noarch source tree while keeping them for %check.
rm -f %{buildroot}%{go_sys_gopath}/%{go_import_path}/testdata/sfx.exe

%files
%doc CHANGELOG.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
