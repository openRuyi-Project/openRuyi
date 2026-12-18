# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           zstd-seekable-format-go
%define go_import_path  github.com/a1ex3/zstd-seekable-format-go/pkg

Name:           go-github-a1ex3-zstd-seekable-format-go
Version:        0.10.0
Release:        %autorelease
Summary:        Seekable Zstandard compression for Go
License:        MIT
URL:            https://github.com/a1ex3/zstd-seekable-format-go
#!RemoteAsset:  sha256:ac2cdefc4014322f0dd5318698ebdeaf40a0a89610a7059b8eca7ed4e123a41e
Source0:        https://github.com/a1ex3/zstd-seekable-format-go/archive/pkg/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/cespare/xxhash/v2)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/google/btree)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sync/errgroup)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

%description
This library reads and writes the Zstandard seekable format, supporting
random access to compressed streams using uncompressed offsets.

%prep -a
# Package the complete pkg module from this monorepo archive.
cp LICENSE pkg/
cp README.md pkg/
find . -maxdepth 1 -mindepth 1 -not -name pkg -exec rm -rf {} +
shopt -s dotglob
mv pkg/* .
rmdir pkg

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
