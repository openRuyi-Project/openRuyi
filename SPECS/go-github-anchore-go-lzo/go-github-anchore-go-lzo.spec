# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-lzo
%define go_import_path  github.com/anchore/go-lzo

Name:           go-github-anchore-go-lzo
Version:        0.1.0
Release:        %autorelease
Summary:        LZO compression support for Go
License:        MIT
URL:            https://github.com/anchore/go-lzo
#!RemoteAsset:  sha256:101682258fe57d5b56655d5a8f448b45b2a573201827bf1af80e70e28712fdb0
Source0:        https://github.com/anchore/go-lzo/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Testdata: safely grow the LZO decompression buffer.
Patch2000:      2000-fix-reference-codec-buffer-growth.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
# Compile the upstream C reference codec locally for the Go tests.
BuildRequires:  lzo-devel

Provides:       go(%{go_import_path}) = %{version}

%description
This package implements LZO compression and decompression in Go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
