# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gliderssh
%define go_import_path  github.com/tailscale/gliderssh
%define commit_id       31f7cf365d3ad8a039e3691debb322d4d7f189f8

Name:           go-github-tailscale-gliderssh
Version:        0+git20261026.31f7cf3
Release:        %autorelease
Summary:        SSH server framework used by Tailscale
License:        BSD-3-Clause
URL:            https://github.com/tailscale/gliderssh
#!RemoteAsset:  sha256:22cc7cc60b4306d05f3c8946a10cd0dad625782076c63ea6e7d3c730b08bc8ea
Source0:        https://github.com/tailscale/gliderssh/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/anmitsu/go-shlex)
BuildRequires:  go(golang.org/x/crypto)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/anmitsu/go-shlex)
Requires:       go(golang.org/x/crypto)

%description
Gliderssh wraps the Go SSH implementation with a server API for sessions,
authentication, channels and forwarding.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
