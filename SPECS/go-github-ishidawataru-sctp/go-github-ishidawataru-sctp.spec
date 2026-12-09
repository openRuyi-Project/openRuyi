# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           sctp
%define go_import_path  github.com/ishidawataru/sctp
%define commit_id       7ff4192f6ff2b4b181ec7dce269bdf4076ff90a0

Name:           go-github-ishidawataru-sctp
Version:        0+git20261201.7ff4192
Release:        %autorelease
Summary:        SCTP sockets for Go
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://github.com/ishidawataru/sctp
#!RemoteAsset:  sha256:1009ecd7afa9c7aaeea66095c21df6dbb136b894336a8ad492b0f0f4b1eeedbb
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# The accept test must not close associations during the client handshake.
Patch2000:      2000-wait-for-client-before-closing-accepted-socket.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides Stream Control Transmission Protocol sockets
and stream management for Go applications.

%prep -a
# Upstream examples and demonstration commands are separate from the library.
rm -rf example

%files
%doc README.md
%license LICENSE GO_LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
