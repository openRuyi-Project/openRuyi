# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           wycheproof
%define go_import_path  github.com/c2sp/wycheproof
%define commit_id       fca0d3ba9f1286c3af57801ace39c633e29a88f1

Name:           go-github-c2sp-wycheproof
Version:        0+git20261128.fca0d3b
Release:        %autorelease
Summary:        Project Wycheproof cryptographic test vectors packaged as a Go module
License:        Apache-2.0
URL:            https://github.com/C2SP/wycheproof
#!RemoteAsset:  sha256:7c5b6e660a39d7addc4d50ac12d9a6bd6948acd37c847ea934b17b087ae3049c
Source0:        https://github.com/C2SP/wycheproof/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(filippo.io/edwards25519)
BuildRequires:  go(github.com/santhosh-tekuri/jsonschema/v6)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(filippo.io/edwards25519)
Requires:       go(github.com/santhosh-tekuri/jsonschema/v6)

%description
github.com/c2sp/wycheproof provides the C2SP Project Wycheproof cryptographic
test vectors and JSON schemas packaged for import by Go cryptographic libraries
and test suites.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
