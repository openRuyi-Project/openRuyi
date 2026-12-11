# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           goexpect
%define go_import_path  github.com/tailscale/goexpect
%define commit_id 6e8c725cea41c34048c42bdeb0bd1a6fbf94995d

Name:           go-github-tailscale-goexpect
Version:        0+git20210902.6e8c725
Release:        %autorelease
Summary:        Expect-style process interactions for Go
License:        BSD-3-Clause
URL:            https://github.com/tailscale/goexpect
#!RemoteAsset:  sha256:2ddf6436f7c4f6f035d853d37d881f8170c41e1d2c93d147078b7681aa690f4b
Source0:        https://github.com/tailscale/goexpect/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.27 vet rejects legacy formatting in the upstream test and error paths.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/goterm)
BuildRequires:  go(github.com/ziutek/telnet)
BuildRequires:  go(golang.org/x/crypto)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/google/goterm)
Requires:       go(github.com/ziutek/telnet)
Requires:       go(golang.org/x/crypto)

%description
This package interacts with processes and sessions using expect-style
pattern matching, timeouts and scripted responses.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
