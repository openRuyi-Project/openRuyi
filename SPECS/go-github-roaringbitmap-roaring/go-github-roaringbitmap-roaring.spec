# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           roaring
%define go_import_path  github.com/RoaringBitmap/roaring

Name:           go-github-roaringbitmap-roaring
Version:        0.4.7
Release:        %autorelease
Summary:        Compressed Roaring bitmaps for Go
License:        Apache-2.0
URL:            https://github.com/RoaringBitmap/roaring
#!RemoteAsset:  sha256:bb23040cade98cb69e040daf65318c71b106c0554419d9171cf1f4d533ba5e71
Source0:        https://github.com/RoaringBitmap/roaring/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Initialize test verbosity after parsing flags.
Patch2000:      2000-initialize-verbosity-in-testmain.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/glycerine/go-unsnap-stream)
BuildRequires:  go(github.com/smartystreets/goconvey)
BuildRequires:  go(github.com/tinylib/msgp)
BuildRequires:  go(github.com/willf/bitset)

Provides:       go(%{go_import_path}) = %{version}

%description
This library implements compressed Roaring bitmaps with efficient
set operations, iteration, and serialization.

%files
%doc README.md
%license LICENSE LICENSE-2.0.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
