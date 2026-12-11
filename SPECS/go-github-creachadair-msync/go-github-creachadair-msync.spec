# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           msync
%define go_import_path  github.com/creachadair/msync

Name:           go-github-creachadair-msync
Version:        0.10.1
Release:        %autorelease
Summary:        Concurrency primitives for Go
License:        BSD-3-Clause
URL:            https://github.com/creachadair/msync
#!RemoteAsset:  sha256:ca4ee948e58f165797e4faf16d1cd3729fcb4c2d4694ab81cb397fe0b7eeaac3
Source0:        https://github.com/creachadair/msync/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
# mds depends on msync. Use its source only for msync's test helpers to avoid
# a build cycle; no mds files are installed in this package.
#!RemoteAsset:  sha256:f6960fcccc18daa04eba39fc1d35a243787c69d69c922bee27b60c5b42fc7342
Source1:        https://github.com/creachadair/mds/archive/v0.31.0.tar.gz#/mds-0.31.0.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp)

Provides:       go(%{go_import_path}) = %{version}

%description
Msync provides throttling, triggers, queues and synchronization primitives
for concurrent Go programs.

%check -p
mkdir -p %{_builddir}/go/src/github.com/creachadair/mds
tar -xf %{SOURCE1} --strip-components=1 \
    -C %{_builddir}/go/src/github.com/creachadair/mds

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
