# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-nix
%define go_import_path  github.com/nix-community/go-nix
%define commit_id       4bdde671e0a123e7ac8df2bbd2bcbb2f316f5f55

Name:           go-github-nix-community-go-nix
Version:        0+git20250101.4bdde67
Release:        %autorelease
Summary:        Go library for github.com/nix-community/go-nix
License:        Apache-2.0
URL:            https://github.com/nix-community/go-nix
#!RemoteAsset:  sha256:302637aec913a9232582f4b391e59b9f4df3e16f96b8f8af110f4d3c03ce958d
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n go-nix-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/adrg/xdg)
BuildRequires:  go(github.com/alecthomas/kong)
BuildRequires:  go(github.com/dgraph-io/badger/v3)
BuildRequires:  go(github.com/mattn/go-sqlite3)
BuildRequires:  go(github.com/multiformats/go-multihash)
BuildRequires:  go(github.com/nsf/jsondiff)
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/adrg/xdg)
Requires:       go(github.com/alecthomas/kong)
Requires:       go(github.com/dgraph-io/badger/v3)
Requires:       go(github.com/mattn/go-sqlite3)
Requires:       go(github.com/multiformats/go-multihash)
Requires:       go(github.com/nsf/jsondiff)
Requires:       go(github.com/stretchr/testify)

%description
This package provides the Go library source for github.com/nix-community/go-nix.

%install -a
# Remove binary test fixtures from shipped noarch source tree while keeping them for %check.
rm -f %{buildroot}%{go_sys_gopath}/%{go_import_path}/test/testdata/nar_1094wph9z4nwlgvsd53abfz8i117ykiv5dwnq9nnhz846s7xqd7d.nar_bin_arp

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
