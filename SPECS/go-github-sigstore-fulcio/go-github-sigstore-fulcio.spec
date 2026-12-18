# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           fulcio
%define go_import_path  github.com/sigstore/fulcio

Name:           go-github-sigstore-fulcio
Version:        1.9.0
Release:        %autorelease
Summary:        Go library packages for the Sigstore Fulcio code-signing CA
License:        Apache-2.0
URL:            https://github.com/sigstore/fulcio
#!RemoteAsset:  sha256:e86e8322a9d7396192ae0ea48501db2791be20366f621406224c0127883339ba
Source0:        https://github.com/sigstore/fulcio/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(cloud.google.com/go)
BuildRequires:  go(github.com/PaesslerAG/jsonpath)
BuildRequires:  go(github.com/asaskevich/govalidator)
BuildRequires:  go(github.com/coreos/go-oidc/v3)
BuildRequires:  go(github.com/fsnotify/fsnotify)
BuildRequires:  go(github.com/google/certificate-transparency-go)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/grpc-ecosystem/grpc-gateway/v2)
BuildRequires:  go(github.com/magiconair/properties)
BuildRequires:  go(github.com/sigstore/sigstore)
BuildRequires:  go(github.com/spiffe/go-spiffe/v2)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(google.golang.org/api)
BuildRequires:  go(google.golang.org/genproto)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(cloud.google.com/go)
Requires:       go(github.com/PaesslerAG/jsonpath)
Requires:       go(github.com/asaskevich/govalidator)
Requires:       go(github.com/coreos/go-oidc/v3)
Requires:       go(github.com/fsnotify/fsnotify)
Requires:       go(github.com/google/certificate-transparency-go)
Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/grpc-ecosystem/grpc-gateway/v2)
Requires:       go(github.com/sigstore/sigstore)
Requires:       go(github.com/spiffe/go-spiffe/v2)
Requires:       go(google.golang.org/api)
Requires:       go(google.golang.org/genproto)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)

%description
github.com/sigstore/fulcio provides Go certificate, identity, and protobuf API
packages for verifying Fulcio-issued ephemeral code-signing certificates.

%prep -a
# Keep core certificate and protobuf API libraries without CA/identity/server backends.
rm -rf cmd config docs examples hack main.go \
       pkg/ca pkg/certmaker pkg/challenges pkg/config pkg/identity \
       pkg/log pkg/server release test third_party tools

%files
%doc CHANGELOG.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
