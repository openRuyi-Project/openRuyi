# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           nftables
%define go_import_path  github.com/google/nftables

Name:           go-github-google-nftables
Version:        0.3.0
Release:        %autorelease
Summary:        Linux nftables interface for Go
License:        Apache-2.0
URL:            https://github.com/google/nftables
#!RemoteAsset:  sha256:177916fe1b9ff8cd7c5675973399e1ee2f38577ba5f97aecb4accdadebbce5ed
Source0:        https://github.com/google/nftables/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/mdlayher/netlink)
BuildRequires:  go(github.com/vishvananda/netlink)
BuildRequires:  go(github.com/vishvananda/netns)
BuildRequires:  go(golang.org/x/sys/unix)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/mdlayher/netlink)
Requires:       go(github.com/vishvananda/netns)
Requires:       go(golang.org/x/sys/unix)

%description
This package manages Linux nftables tables, chains, rules and expressions
through netlink without requiring libnftnl.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
