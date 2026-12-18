# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           dev-tunnels
%define go_import_path  github.com/microsoft/dev-tunnels

Name:           go-github-microsoft-dev-tunnels
Version:        0.2.0
Release:        %autorelease
Summary:        Microsoft Dev Tunnels Go SDK
License:        MIT
URL:            https://github.com/microsoft/dev-tunnels
#!RemoteAsset:  sha256:40417fc38bf6adbcfd2e25e0811b6d0adb98a363c83f731d49a30a5783ba0fa6
Source0:        https://github.com/microsoft/dev-tunnels/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Disable Go 1.26 vet format check and skip live cloud integration tests requiring a user token.
BuildOption(check):  -vet=off -skip '^(TestTunnel(CreateDelete|CreateUpdateDelete|CreateUpdateTwiceDelete|CreateGetDelete|AddPort|DeletePort|UpdatePort|ListPorts|Endpoints)|TestListTunnels)$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/gorilla/websocket)
BuildRequires:  go(github.com/rodaine/table)
BuildRequires:  go(golang.org/x/crypto)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/gorilla/websocket)
Requires:       go(github.com/rodaine/table)
Requires:       go(golang.org/x/crypto)

%description
dev-tunnels provides the Go SDK for creating, connecting, managing, and
port-forwarding Microsoft Dev Tunnels sessions.

%prep -a
# Keep only the Go module sources and prune non-Go SDK trees and examples.
rm -rf cs java rs samples ts go/tunnels/examples

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
