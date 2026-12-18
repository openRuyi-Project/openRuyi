# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           archives
%define go_import_path  github.com/mholt/archives

Name:           go-github-mholt-archives
Version:        0.1.5
Release:        %autorelease
Summary:        Go library for github.com/mholt/archives
License:        MIT
URL:            https://github.com/mholt/archives
#!RemoteAsset:  sha256:d14aa75a0ab0b70d265830a370e992530bf22ca66199b53818ee67fc7cc40eae
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/STARRY-S/zip)
BuildRequires:  go(github.com/andybalholm/brotli)
BuildRequires:  go(github.com/bodgit/sevenzip)
BuildRequires:  go(github.com/dsnet/compress)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/klauspost/pgzip)
BuildRequires:  go(github.com/mikelolasagasti/xz)
BuildRequires:  go(github.com/minio/minlz)
BuildRequires:  go(github.com/nwaples/rardecode/v2)
BuildRequires:  go(github.com/pierrec/lz4/v4)
BuildRequires:  go(github.com/sorairolake/lzip-go)
BuildRequires:  go(github.com/ulikunitz/xz)
BuildRequires:  go(golang.org/x/text)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/STARRY-S/zip)
Requires:       go(github.com/andybalholm/brotli)
Requires:       go(github.com/bodgit/sevenzip)
Requires:       go(github.com/dsnet/compress)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/klauspost/pgzip)
Requires:       go(github.com/mikelolasagasti/xz)
Requires:       go(github.com/minio/minlz)
Requires:       go(github.com/nwaples/rardecode/v2)
Requires:       go(github.com/pierrec/lz4/v4)
Requires:       go(github.com/sorairolake/lzip-go)
Requires:       go(github.com/ulikunitz/xz)
Requires:       go(golang.org/x/text)

%description
This package provides the Go library source for github.com/mholt/archives.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
