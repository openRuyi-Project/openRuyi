# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           twirp
%define go_import_path  github.com/twitchtv/twirp

Name:           go-github-twitchtv-twirp
Version:        8.1.3
Release:        %autorelease
Summary:        Simple RPC framework with protobuf service definitions for Go
License:        Apache-2.0
URL:            https://github.com/twitchtv/twirp
#!RemoteAsset:  sha256:ca1c560001a98dfd3b1a7805febfc7735304705b3d32625b5d875485d9a56dca
Source0:        https://github.com/twitchtv/twirp/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Legacy internal/twirptest triggers Go 1.26 go vet format string errors.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(google.golang.org/protobuf)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/pkg/errors)
Requires:       go(google.golang.org/protobuf)

%description
Twirp is a simple RPC framework built on protocol buffers providing runtime
client and server helpers and HTTP/JSON and protobuf wire serialization in Go.

%prep -a
# Remove vendored tools, vendored dependencies, and demo example programs.
rm -rf _tools vendor example

%files
%doc README.md
%license LICENSE NOTICE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
