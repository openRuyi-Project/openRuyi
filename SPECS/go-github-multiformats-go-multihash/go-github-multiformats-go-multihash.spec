# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-multihash
%define go_import_path  github.com/multiformats/go-multihash

Name:           go-github-multiformats-go-multihash
Version:        0.2.1
Release:        %autorelease
Summary:        Go library for github.com/multiformats/go-multihash
License:        MIT
URL:            https://github.com/multiformats/go-multihash
#!RemoteAsset:  sha256:5233690ffb991bff3345de44a86381f598fab3399cb0e3413b34c1b3260cf661
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Upstream tarball leaves spec/multicodec and spec/multihash git submodules unpopulated.
BuildOption(check):  -skip '^TestSpec$|^TestSpecVectors$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/minio/sha256-simd)
BuildRequires:  go(github.com/mr-tron/base58)
BuildRequires:  go(github.com/multiformats/go-varint)
BuildRequires:  go(github.com/spaolacci/murmur3)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(lukechampine.com/blake3)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/minio/sha256-simd)
Requires:       go(github.com/mr-tron/base58)
Requires:       go(github.com/multiformats/go-varint)
Requires:       go(github.com/spaolacci/murmur3)
Requires:       go(golang.org/x/crypto)
Requires:       go(lukechampine.com/blake3)

%description
This package provides the Go library source for github.com/multiformats/go-multihash.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
