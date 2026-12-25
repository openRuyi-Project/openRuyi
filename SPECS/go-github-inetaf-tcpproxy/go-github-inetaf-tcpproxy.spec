# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tcpproxy
%define go_import_path  github.com/inetaf/tcpproxy
%define commit_id       c159a60511096e475e3489ce13ae57e752c78f99

Name:           go-github-inetaf-tcpproxy
Version:        0+git20261202.c159a60
Release:        %autorelease
Summary:        TCP proxies with HTTP and TLS routing
License:        Apache-2.0
URL:            https://github.com/inetaf/tcpproxy
#!RemoteAsset:  sha256:4a9b1354c378c26324f73e7aa8bb5f55a66c53737829713e8c33887d1e767052
Source0:        https://github.com/inetaf/tcpproxy/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/armon/go-proxyproto)

Provides:       go(github.com/inetaf/tcpproxy) = %{version}

%description
Tcpproxy builds TCP proxies with optional routing based on HTTP Host
headers and TLS Server Name Indication.

%prep -a
# Packagecloud maintenance scripts are not part of the proxy library.
rm -rf scripts
rm -rf %{_builddir}/go/src/%{go_import_path}/scripts

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
