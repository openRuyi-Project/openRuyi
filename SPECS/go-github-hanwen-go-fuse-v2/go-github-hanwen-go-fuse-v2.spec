# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-fuse
%define go_import_path  github.com/hanwen/go-fuse/v2
# These packages contain tests that require OBS to expose the FUSE control
# filesystem, enable user_allow_other, or provide stable statfs values.
# - Jvle
%define go_test_exclude %{shrink:
    %{go_import_path}/fs
    %{go_import_path}/fuse
}

Name:           go-github-hanwen-go-fuse-v2
Version:        2.11.0
Release:        %autorelease
Summary:        Go bindings for writing FUSE file systems
License:        BSD-3-Clause
URL:            https://github.com/hanwen/go-fuse
#!RemoteAsset:  sha256:62a5b972d215cbc3f550d5d251aef1239f271a7f0b57e76f16542775bd6aab20
Source0:        https://github.com/hanwen/go-fuse/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# https://github.com/hanwen/go-fuse/commit/5124b5a9b5de85e4d137464a58532d7e13b91060
Patch1000:      1000-support-barriers-on-riscv64.patch

BuildOption(check):  -skip "$test_skip"

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  fuse3
BuildRequires:  go(github.com/kylelemons/godebug)
BuildRequires:  go(github.com/moby/sys/mountinfo)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)

Requires:       go(golang.org/x/sys)

%description
Go native bindings for the FUSE kernel module.

%check -p
# Free space on shared OBS workers can change between statfs calls.
test_skip='^TestNonVerbose(F)?StatFs$'
# Only omit kernel mount tests on workers without a FUSE device.
if [ ! -c /dev/fuse ]; then
    mount_tests='Access|Basic|CacheControl|Chgrp|Create|CreateDeletions|DefaultNodeGetAttr'
    mount_tests="$mount_tests|DefaultNodeMount|DefaultRead|DefaultXAttr|DelRename|Delete|DeleteMarker"
    mount_tests="$mount_tests|DeleteNotify|DeleteRevert|DeletedUnmount|DoubleOpen|EmptyXAttr|FSetAttr"
    mount_tests="$mount_tests|FSync|Fallocate|FlockExclusive|FlockInvoked|FopenKeepCache|GetAttrRace"
    mount_tests="$mount_tests|InodeNotify|Ioctl|LargeDirRead|LinkCreate|LinkExisting|LinkForget|Liveness"
    mount_tests="$mount_tests|LookupKnownChildrenAttrCopied|MemNodeFsBasic|MemNodeFsWrite|MemNodeSetattr"
    mount_tests="$mount_tests|Mknod|MountOnExisting|MountReaddir|MountRename|MultiZipFs|MultiZipReadonly"
    mount_tests="$mount_tests|NegativeTime|NewStatFs|NilFileTruncation|NoFile|NoLockSupport|NoOpen"
    mount_tests="$mount_tests|NodeParallelLookup|NodeRead|Nonseekable|OpenUnreadable|OriginalIsSymlink"
    mount_tests="$mount_tests|OwnerDefault|OwnerOverride|OwnerRoot|Posix|Promote|ReadLarge"
    mount_tests="$mount_tests|ReadLargeMemCheck|ReadThrough|ReadZero|Readdir|ReaddirInodes|ReaddirPlusSeek"
    mount_tests="$mount_tests|ReaddirRename|ReaddirRoot|RecursiveMount|Remove|SpecialEntries|Tar|Touch"
    mount_tests="$mount_tests|Umask|UpdateNode|UtimesNano|WriteLarge|WriteThrough|XAttrNoAttrs"
    mount_tests="$mount_tests|XAttrNoExist|XAttrRead"
    test_skip="$test_skip|^Test($mount_tests)$"
fi

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
