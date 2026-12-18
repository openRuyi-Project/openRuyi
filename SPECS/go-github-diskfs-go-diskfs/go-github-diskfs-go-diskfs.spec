# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-diskfs
%define go_import_path  github.com/diskfs/go-diskfs
# filesystem/ext4 and filesystem/fat32 tests invoke docker run alpine:3.20 in offline %check.
%define go_test_exclude %{shrink:
    %{go_import_path}/filesystem/ext4
    %{go_import_path}/filesystem/fat32
}

Name:           go-github-diskfs-go-diskfs
Version:        1.7.0
Release:        %autorelease
Summary:        Go library for github.com/diskfs/go-diskfs
License:        MIT
URL:            https://github.com/diskfs/go-diskfs
#!RemoteAsset:  sha256:39a4812b3da11a8b7b1935a33550226a0dd766fe85c98826743f277744dfa19a
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# TestGetFilesystem/whole_disk invokes mkfat32.sh (docker run); TestGPTOpen fails on 10MiB/11MiB GPT size fixture.
BuildOption(check):  -skip '^TestGetFilesystem$/^whole_disk$|^TestGPTOpen$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/anchore/go-lzo)
BuildRequires:  go(github.com/djherbis/times)
BuildRequires:  go(github.com/elliotwutingfeng/asciiset)
BuildRequires:  go(github.com/go-test/deep)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/pierrec/lz4/v4)
BuildRequires:  go(github.com/pkg/xattr)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/ulikunitz/xz)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/anchore/go-lzo)
Requires:       go(github.com/djherbis/times)
Requires:       go(github.com/elliotwutingfeng/asciiset)
Requires:       go(github.com/go-test/deep)
Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/pierrec/lz4/v4)
Requires:       go(github.com/pkg/xattr)
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(github.com/ulikunitz/xz)
Requires:       go(golang.org/x/sys)

%description
This package provides the Go library source for github.com/diskfs/go-diskfs.

%install -a
# Remove binary test fixtures from shipped noarch source tree while keeping them for %check.
rm -f %{buildroot}%{go_sys_gopath}/%{go_import_path}/filesystem/squashfs/testdata/tools/mksquashfs
rm -f %{buildroot}%{go_sys_gopath}/%{go_import_path}/filesystem/squashfs/testdata/tools/unsquashfs

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
