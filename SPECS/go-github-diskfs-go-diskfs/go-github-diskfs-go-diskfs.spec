# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-diskfs
%define go_import_path  github.com/diskfs/go-diskfs

# These TestMain functions generate fixtures with privileged Docker mounts.
# Compile their tests below, retaining all source and static test fixtures.
%global go_test_exclude %{shrink:
    github.com/diskfs/go-diskfs/filesystem/ext4
    github.com/diskfs/go-diskfs/filesystem/fat32
}

Name:           go-github-diskfs-go-diskfs
Version:        1.9.4
Release:        %autorelease
Summary:        Disk image and filesystem manipulation in Go
License:        MIT
URL:            https://github.com/diskfs/go-diskfs
#!RemoteAsset:  sha256:6ba85a369b65fc61f5978967f62c3083610f4093f6d1eed01fd56bf605fd23cb
Source0:        https://github.com/diskfs/go-diskfs/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# This subtest also generates a new FAT32 image through Docker.
BuildOption(check):  -skip '^TestGetFilesystem$/^whole_disk$'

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
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/pierrec/lz4/v4)
Requires:       go(github.com/pkg/xattr)
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(github.com/ulikunitz/xz)
Requires:       go(golang.org/x/sys)

%description
Diskfs creates and manipulates disk images, partition tables and
filesystems without mounting them or invoking external filesystem tools.

%check -p
%go_common
%go_prep
for filesystem in ext4 fat32; do
    go test -c -o "%{_builddir}/$filesystem.test" \
        "%{go_import_path}/filesystem/$filesystem"
done

%install -a
# Retain the ELF reference tools through tests, but omit them from noarch sources.
rm -f %{buildroot}%{go_sys_gopath}/%{go_import_path}/filesystem/squashfs/testdata/tools/mksquashfs \
      %{buildroot}%{go_sys_gopath}/%{go_import_path}/filesystem/squashfs/testdata/tools/unsquashfs

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
