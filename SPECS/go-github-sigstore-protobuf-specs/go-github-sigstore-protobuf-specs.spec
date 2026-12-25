# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           protobuf-specs
%define go_import_path  github.com/sigstore/protobuf-specs

Name:           go-github-sigstore-protobuf-specs
Version:        0.5.2
Release:        %autorelease
Summary:        Generated Go protobuf bindings for Sigstore data formats
License:        Apache-2.0
URL:            https://github.com/sigstore/protobuf-specs
#!RemoteAsset:  sha256:09871209c59257f15a6766056f30293faded252e9fb3180e62b7d0f02f9b7f01
Source0:        https://github.com/sigstore/protobuf-specs/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(google.golang.org/genproto)
BuildRequires:  go(google.golang.org/protobuf)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(google.golang.org/genproto)
Requires:       go(google.golang.org/protobuf)

%description
github.com/sigstore/protobuf-specs holds the protobuf definitions and
generated Go bindings for Sigstore bundles, certificates, and verification
materials.

%prep -a
# Remove nested protoc container builder Go module.
rm -rf protoc-builder

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
