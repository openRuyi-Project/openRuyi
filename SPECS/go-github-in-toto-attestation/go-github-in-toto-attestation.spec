# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           attestation
%define go_import_path  github.com/in-toto/attestation

Name:           go-github-in-toto-attestation
Version:        1.2.0
Release:        %autorelease
Summary:        Go types and protobuf definitions for in-toto attestations
License:        Apache-2.0
URL:            https://github.com/in-toto/attestation
#!RemoteAsset:  sha256:e5bc368d07837070a9f4914749a169837e4b3da9702806f5de108e687d695935
Source0:        https://github.com/in-toto/attestation/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(google.golang.org/protobuf)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(google.golang.org/protobuf)

%description
github.com/in-toto/attestation provides the Go protobuf types and helper
packages for in-toto attestation statements and predicates.

%prep -a
rm -rf examples

%files
%doc README.md go/README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
