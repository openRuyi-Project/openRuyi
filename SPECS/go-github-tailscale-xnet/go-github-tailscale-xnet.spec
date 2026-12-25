# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           xnet
%define go_import_path  github.com/tailscale/xnet
%define commit_id       8497ac4dab2ebe74951b8e0e2780eee4fe8b1c9a

Name:           go-github-tailscale-xnet
Version:        0+git20240729.8497ac4
Release:        %autorelease
Summary:        Networking extensions used by Tailscale
License:        BSD-3-Clause
URL:            https://github.com/tailscale/xnet
#!RemoteAsset:  sha256:4992ee7a52caf8542c9db7f6936a2155820771f5d86f3de691ce82465ab98c9e
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.27 vet rejects legacy formatting in the upstream test and error paths.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/text)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/term)
Requires:       go(golang.org/x/text)

%description
This package contains Tailscale's fork of the Go networking extensions,
including HTTP, DNS, IP, proxy, WebSocket and network testing packages.

%files
%doc README.md CONTRIBUTING.md
%license LICENSE PATENTS
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
