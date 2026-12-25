# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           ristretto
%define go_import_path  github.com/dgraph-io/ristretto

Name:           go-github-dgraph-io-ristretto
Version:        0.1.1
Release:        %autorelease
Summary:        Go library for github.com/dgraph-io/ristretto
License:        Apache-2.0
URL:            https://github.com/dgraph-io/ristretto
#!RemoteAsset:  sha256:79cb6e5fd11eb795c5e53ff4eeb9adc58339a5cdf542f3a963c96dea716caf99
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/cespare/xxhash/v2)
BuildRequires:  go(github.com/dgryski/go-farm)
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/golang/glog)
BuildRequires:  go(github.com/mmcloughlin/avo)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/cespare/xxhash/v2)
Requires:       go(github.com/dgryski/go-farm)
Requires:       go(github.com/dustin/go-humanize)
Requires:       go(github.com/golang/glog)
Requires:       go(github.com/mmcloughlin/avo)
Requires:       go(github.com/pkg/errors)
Requires:       go(github.com/stretchr/testify)
Requires:       go(golang.org/x/sys)

%description
This package provides the Go library source for github.com/dgraph-io/ristretto.

%prep -a
# SYS_MREMAP returns only the mapped address in a0; a1 retains old_size on riscv64 (same issue as upstream mremap_linux_arm64.go).
sed -i \
    -e '/"fmt"/d' \
    -e 's/mmapAddr, mmapSize, errno :=/mmapAddr, _, errno :=/' \
    -e '/if mmapSize != uintptr(size) {/,+2d' \
    z/mremap_linux.go

%files
%doc CHANGELOG.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
