# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           compress
%define go_import_path  github.com/dsnet/compress
%define commit_id       39efe44ab707ffd2c1ef32cc7dbebfe584718686
# internal/cgo/* and internal/tool/bench test optional C library wrappers (brotli/bzip2/lzma/zlib/zstd).
%define go_test_exclude %{go_import_path}/internal/tool/bench
%define go_test_exclude_glob %{go_import_path}/internal/cgo/*

Name:           go-github-dsnet-compress
Version:        0.0.2~0.git20230904.39efe44
Release:        %autorelease
Summary:        Go library for github.com/dsnet/compress
License:        BSD-2-Clause
URL:            https://github.com/dsnet/compress
#!RemoteAsset:  sha256:211159ca5f15dc87759031383cee73c0bfbfc4ad1ce5a28c576865f452c2e3d5
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n compress-%{commit_id}
# bzip2/reader.go panicf triggers Go vet.
BuildOption(check):  -vet=off

# Verify xflate Writer via Reader round-trip instead of brittle Go stdlib flate bitstream bytes.
Patch0:         0001-xflate-verify-roundtrip-instead-of-flate-bitstream.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/dsnet/golib)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/ulikunitz/xz)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/dsnet/golib)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/ulikunitz/xz)

%description
This package provides the Go library source for github.com/dsnet/compress.

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
