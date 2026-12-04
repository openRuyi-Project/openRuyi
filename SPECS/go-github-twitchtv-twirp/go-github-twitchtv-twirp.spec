# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           twirp
%define go_import_path  github.com/twitchtv/twirp

Name:           go-github-twitchtv-twirp
Version:        5.8.0
Release:        %autorelease
Summary:        RPC framework for Go
License:        Apache-2.0
URL:            https://github.com/twitchtv/twirp
#!RemoteAsset:  sha256:16d4dc9afa235ac66a4542eb850a67705ee5e3c02741c356af1b4895bd8a44d9
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.27 vet rejects legacy format calls and example names; run all tests.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/gogo/protobuf)
BuildRequires:  go(github.com/golang/protobuf)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/gogo/protobuf)
Requires:       go(github.com/golang/protobuf)
Requires:       go(github.com/pkg/errors)

%description
Twirp provides HTTP-based RPC servers, clients and protocol helpers.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
