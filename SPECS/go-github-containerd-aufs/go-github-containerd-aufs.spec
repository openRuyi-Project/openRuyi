# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           aufs
%define go_import_path  github.com/containerd/aufs

Name:           go-github-containerd-aufs
Version:        1.0.0
Release:        %autorelease
Summary:        containerd AUFS snapshotter Go library
License:        Apache-2.0
URL:            https://github.com/containerd/aufs
#!RemoteAsset:  sha256:1bd79f4fdccfa14eebaf0f241c81b97c3a0825d667d08e9e3a2250bc84ad1e2b
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Root integration tests invoke mount/aufs syscalls unavailable in OBS sandbox.
BuildOption(check):  -vet=off -skip '^TestMounts$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/containerd/containerd)
BuildRequires:  go(github.com/containerd/continuity)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(github.com/containerd/aufs) = %{version}

Requires:       go(github.com/containerd/containerd)
Requires:       go(github.com/containerd/continuity)
Requires:       go(github.com/pkg/errors)
Requires:       go(golang.org/x/sys)

%description
This package provides the AUFS snapshotter plugin and library for containerd v1.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
