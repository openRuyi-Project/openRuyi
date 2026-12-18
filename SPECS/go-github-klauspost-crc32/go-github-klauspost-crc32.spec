# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           crc32
%define go_import_path  github.com/klauspost/crc32

Name:           go-github-klauspost-crc32
Version:        1.3.0
Release:        %autorelease
Summary:        Optimized CRC32 checksums for Go
License:        BSD-3-Clause
URL:            https://github.com/klauspost/crc32
#!RemoteAsset:  sha256:9778d0fc96d4b20247f3cb06243e4636611667a117b23b6389ea390c0a774ed1
Source0:        https://github.com/klauspost/crc32/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/sys)

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides a replacement for Go's hash/crc32 package with
optimized checksum implementations and portable fallbacks.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
