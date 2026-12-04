# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tailscale
%define go_import_path  tailscale.com/client/tailscale/v2

Name:           go-tailscale-client-tailscale-v2
Version:        2.10.1
Release:        %autorelease
Summary:        Tailscale API client for Go
License:        MIT
URL:            https://github.com/tailscale/tailscale-client-go-v2
#!RemoteAsset:  sha256:0703704a1fdaf9ae6c93292ca0e79fd681f501f5b3ab5b908d2177962bab1de2
Source0:        https://github.com/tailscale/tailscale-client-go-v2/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/tailscale/hujson)
BuildRequires:  go(golang.org/x/oauth2)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/tailscale/hujson)
Requires:       go(golang.org/x/oauth2)

%description
This package provides a Go client for the Tailscale management API.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
