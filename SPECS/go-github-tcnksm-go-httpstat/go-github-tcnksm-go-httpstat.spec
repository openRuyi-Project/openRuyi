# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-httpstat
%define go_import_path  github.com/tcnksm/go-httpstat

Name:           go-github-tcnksm-go-httpstat
Version:        0.2.0
Release:        %autorelease
Summary:        HTTP request timing for Go
License:        MIT
URL:            https://github.com/tcnksm/go-httpstat
#!RemoteAsset:  sha256:42f6fe0985afde00d0317b9be4b6c9bf22df300ce596a3b47547597a5f44662b
Source0:        https://github.com/tcnksm/go-httpstat/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Retain real DNS and TLS timing checks without Internet access.
Patch2000:      2000-use-local-http-timing-servers.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/tcnksm/go-httpstat) = %{version}

%description
Go-httpstat measures DNS lookup, TCP connection, TLS handshake and
HTTP transfer timing through the standard httptrace hooks.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
