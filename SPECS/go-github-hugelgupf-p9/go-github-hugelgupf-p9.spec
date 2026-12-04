# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           p9
%define go_import_path  github.com/hugelgupf/p9

Name:           go-github-hugelgupf-p9
Version:        0.3.0
Release:        %autorelease
Summary:        9P2000.L client and server libraries for Go
License:        Apache-2.0
URL:            https://github.com/hugelgupf/p9
#!RemoteAsset:  sha256:4eca617bff4a2bf4924cc4cfee5ec5fe6af51590cb06068cd239d5f366244c92
Source0:        %{url}/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Preserve guest tests with the current u-root test API.
Patch2000:      2000-replace-removed-root-test-helper.patch
# Retain VM integration tests using the current initramfs builder API.
Patch2001:      2001-use-current-vmtest-initramfs-api.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/hugelgupf/socketpair)
BuildRequires:  go(github.com/hugelgupf/vmtest)
BuildRequires:  go(github.com/u-root/mkuimage)
BuildRequires:  go(github.com/u-root/u-root)
BuildRequires:  go(github.com/u-root/uio)
BuildRequires:  go(golang.org/x/exp/maps)
BuildRequires:  go(golang.org/x/exp/slices)
BuildRequires:  go(golang.org/x/sys/unix)
BuildRequires:  go(google.golang.org/grpc)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/hugelgupf/vmtest)
Requires:       go(github.com/u-root/uio)
Requires:       go(golang.org/x/exp/maps)
Requires:       go(golang.org/x/exp/slices)
Requires:       go(golang.org/x/sys/unix)

%description
P9 implements 9P2000.L clients, servers and filesystem adapters.

%prep -a
# Upstream examples and demonstration commands are separate from the library.
rm -rf cmd

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
