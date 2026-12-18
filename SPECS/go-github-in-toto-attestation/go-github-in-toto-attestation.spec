# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           attestation
%define go_import_path  github.com/in-toto/attestation

Name:           go-github-in-toto-attestation
Version:        1.2.0
Release:        %autorelease
Summary:        The in-toto Attestation Framework provides a specification for generating
License:        Apache-2.0
URL:            https://github.com/in-toto/attestation
#!RemoteAsset:  sha256:e5bc368d07837070a9f4914749a169837e4b3da9702806f5de108e687d695935
Source0:        https://github.com/in-toto/attestation/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(google.golang.org/protobuf/encoding)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect)
BuildRequires:  go(google.golang.org/protobuf/runtime)
BuildRequires:  go(google.golang.org/protobuf/types)

# No importable Go package is installed at this path, so the macro does not generate it.
Provides:       go(github.com/in-toto/attestation) = %{version}

Requires:       go(google.golang.org/protobuf/encoding)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/reflect)
Requires:       go(google.golang.org/protobuf/runtime)
Requires:       go(google.golang.org/protobuf/types)

%description
Go API definitions for in-toto attestations.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
