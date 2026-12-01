# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           iscsinl
%define go_import_path  github.com/u-root/iscsinl
%define commit_id       84c32645822a7778ee4c1023ef31b1f63a8616bf

Name:           go-github-u-root-iscsinl
Version:        0+git20261201.84c3264
Release:        %autorelease
Summary:        iSCSI netlink library for Go
License:        BSD-3-Clause
URL:            https://github.com/u-root/iscsinl
#!RemoteAsset:  sha256:9922582c396278940ea1703cbf36b2810f2e6d5769eb8af7617e9b8ff3ad8641
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/vishvananda/netlink)
BuildRequires:  go(golang.org/x/sys/unix)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/vishvananda/netlink)
Requires:       go(golang.org/x/sys/unix)

%description
Iscsinl configures Linux iSCSI initiator sessions through netlink.

%prep -a
# Upstream examples and demonstration commands are separate from the library.
rm -rf cmd

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
