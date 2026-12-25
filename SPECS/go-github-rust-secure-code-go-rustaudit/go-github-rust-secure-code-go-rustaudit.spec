# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-rustaudit
%define go_import_path  github.com/rust-secure-code/go-rustaudit
%define commit_id       e20ec32e963c5999add5afaa804435b63c180e82

Name:           go-github-rust-secure-code-go-rustaudit
Version:        0+git20250226.e20ec32
Release:        %autorelease
Summary:        Go library for github.com/rust-secure-code/go-rustaudit
License:        MIT
URL:            https://github.com/rust-secure-code/go-rustaudit
#!RemoteAsset:  sha256:db104ca4497b24e2938ba9be41f6f0f4ea4e80711d03199542c51acb907c555f
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n go-rustaudit-%{commit_id}
# TestLinuxRustDependencies, TestWasmRustDependencies, and FuzzWasm expect crate_with_features_bin / wasm_crate.wasm built via test/Dockerfile using cargo + network.
BuildOption(check):  -skip '^TestLinuxRustDependencies$|^TestWasmRustDependencies$|^FuzzWasm$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/stretchr/testify)

%description
This package provides the Go library source for github.com/rust-secure-code/go-rustaudit.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
