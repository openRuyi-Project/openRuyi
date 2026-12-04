# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           zfs
%define go_import_path  github.com/containerd/zfs

Name:           go-github-containerd-zfs
Version:        1.1.0
Release:        %autorelease
Summary:        containerd ZFS snapshotter Go library
License:        Apache-2.0
URL:            https://github.com/containerd/zfs
#!RemoteAsset:  sha256:1e3987edd73205244643bb636bc84c0051ce194a87e1929d9f0e8c6baca87caf
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# ZFS snapshotter tests require kernel ZFS module and privileges.
%define go_test_exclude  %{go_import_path}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/containerd/containerd)
BuildRequires:  go(github.com/containerd/continuity)
BuildRequires:  go(github.com/mistifyio/go-zfs/v3)

Provides:       go(github.com/containerd/zfs) = %{version}

Requires:       go(github.com/containerd/containerd)
Requires:       go(github.com/containerd/continuity)
Requires:       go(github.com/mistifyio/go-zfs/v3)

%description
This package provides the ZFS snapshotter plugin and library for containerd v1.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
