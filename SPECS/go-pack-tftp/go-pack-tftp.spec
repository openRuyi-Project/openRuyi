# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tftp
%define go_import_path  pack.ag/tftp
%define commit_id       07909dfbde3c4e388a7e353351191fbb987ce5a5

Name:           go-pack-tftp
Version:        0+git20181129.07909df
Release:        %autorelease
Summary:        TFTP client and server for Go
License:        MIT
URL:            https://github.com/vcabbage/go-tftp
#!RemoteAsset:  sha256:2a65a8a28eec82baed1259557c02fd7ec420b1042d801aecfa1efb2a5be2ba9e
Source0:        https://github.com/vcabbage/go-tftp/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Validate malformed hosts consistently and isolate test DNS.
Patch2000:      2000-validate-hosts-and-use-local-test-dns.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package implements TFTP clients and servers with protocol option
negotiation and transfer handling.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
