# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           golang-x-crypto
%define go_import_path  github.com/tailscale/golang-x-crypto
%define commit_id c86ca1284b96824c3a6659d30a59cb00668c2719

Name:           go-github-tailscale-golang-x-crypto
Version:        0+git20260720.c86ca12
Release:        %autorelease
Summary:        Cryptography extensions used by Tailscale
License:        BSD-3-Clause
URL:            https://github.com/tailscale/golang-x-crypto
#!RemoteAsset:  sha256:41d8cc8bce42eccf0e88e189f463b2439735b11b8d4e4a68f7a85af0f5c7ef47
Source0:        https://github.com/tailscale/golang-x-crypto/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# This integration test downloads and launches an external Pebble ACME server.
BuildOption(check):  -skip '^TestWithPebble$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/term)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/term)

%description
This package contains the Tailscale-maintained cryptography extensions
used for SSH and related protocol support.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
