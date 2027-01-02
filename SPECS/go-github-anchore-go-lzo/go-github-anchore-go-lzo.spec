# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-lzo
%define go_import_path  github.com/anchore/go-lzo

Name:           go-github-anchore-go-lzo
Version:        0.1.0
Release:        %autorelease
Summary:        Go library for github.com/anchore/go-lzo
License:        MIT
URL:            https://github.com/anchore/go-lzo
#!RemoteAsset:  sha256:101682258fe57d5b56655d5a8f448b45b2a573201827bf1af80e70e28712fdb0
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Compile testdata/lzo-tool.cpp natively for offline %check decompression validation.
BuildRequires:  gcc-c++
BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  lzo-devel

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides the Go library source for github.com/anchore/go-lzo.

%prep -a
# Prevent heap overflow in testdata/lzo-tool.cpp on high-ratio inputs (zeros/repeated) using lzo1x_decompress_safe and a larger retry buffer.
sed -i \
    -e 's/lzo1x_decompress(/lzo1x_decompress_safe(/g' \
    -e 's/estimated_size = input\.size() \* 10;/estimated_size = input.size() * 10 + 1048576;/g' \
    testdata/lzo-tool.cpp

%files
%doc CHANGELOG.md CONTRIBUTING.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
