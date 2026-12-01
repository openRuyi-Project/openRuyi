# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           uio
%define go_import_path  github.com/u-root/uio
%define commit_id d2acac8f37018c514adec45c51f58eace3795df4

Name:           go-github-u-root-uio
Version:        0+git20240224.d2acac8
Release:        %autorelease
Summary:        Go input and output helpers
License:        BSD-3-Clause
URL:            https://github.com/u-root/uio
#!RemoteAsset:  sha256:f25164c2a3f1d161408640e06f61df29284add391dec38fa586bdf2b4dc504d8
Source0:        https://github.com/u-root/uio/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/pierrec/lz4/v4)
BuildRequires:  go(golang.org/x/sys/unix)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/pierrec/lz4/v4)
Requires:       go(golang.org/x/sys/unix)

%description
Uio provides buffered, aligned and bounded input/output helpers for
systems applications.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
