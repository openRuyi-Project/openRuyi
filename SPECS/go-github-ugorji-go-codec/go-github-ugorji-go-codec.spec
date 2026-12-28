# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           codec
%define go_import_path  github.com/ugorji/go/codec

Name:           go-github-ugorji-go-codec
Version:        1.2.14
Release:        %autorelease
Summary:        Idiomatic codec and RPC library for msgpack, cbor, json, and binc
License:        MIT
URL:            https://github.com/ugorji/go
#!RemoteAsset:  sha256:3f77badb32adf2ab02c34a588823fcb3a6977297f9c8c5c782344835350b11a3
Source0:        https://proxy.golang.org/github.com/ugorji/go/codec/@v/v%{version}.zip#/%{_name}-%{version}.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# Upstream decode.go fails Go 1.24+ printf vet check on non-constant format string.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros >= 0.4

%description
High performance, feature-rich idiomatic Go codec/encoding library for binc,
msgpack, cbor, json, and simple formats.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
