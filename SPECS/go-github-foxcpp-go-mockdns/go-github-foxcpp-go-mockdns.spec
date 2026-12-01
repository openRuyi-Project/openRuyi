# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-mockdns
%define go_import_path  github.com/foxcpp/go-mockdns

Name:           go-github-foxcpp-go-mockdns
Version:        1.2.0
Release:        %autorelease
Summary:        Mock DNS server and resolver for Go tests
License:        MIT
URL:            https://github.com/foxcpp/go-mockdns
#!RemoteAsset:  sha256:f8cf1840d84a9baff5229ecbdfd9950bac160f2921d2dfd48cb09d8baf1c65b1
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/miekg/dns)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(github.com/foxcpp/go-mockdns) = %{version}

Requires:       go(github.com/miekg/dns)

%description
go-mockdns provides a lightweight embeddable DNS server and net.Resolver hook
for unit testing DNS lookups without external network dependencies.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
