# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           jsonrpc2
%define go_import_path  github.com/sourcegraph/jsonrpc2

Name:           go-github-sourcegraph-jsonrpc2
Version:        0.2.3
Release:        %autorelease
Summary:        JSON-RPC 2.0 client/server implementation for Go
License:        MIT
URL:            https://github.com/sourcegraph/jsonrpc2
#!RemoteAsset:  sha256:8e42d7033918d819efcdb7eca4b8d505e6b31a27eabefe625cecd1291d50e0f8
Source0:        https://github.com/sourcegraph/jsonrpc2/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/gorilla/websocket)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/gorilla/websocket)

%description
github.com/sourcegraph/jsonrpc2 provides a Go implementation of the JSON-RPC 2.0
protocol with bidirectional communication and websocket streaming support.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
