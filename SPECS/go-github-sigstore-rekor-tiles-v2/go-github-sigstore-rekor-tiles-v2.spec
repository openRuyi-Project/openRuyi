# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           rekor-tiles
%define go_import_path  github.com/sigstore/rekor-tiles/v2

Name:           go-github-sigstore-rekor-tiles-v2
Version:        2.4.0
Release:        %autorelease
Summary:        Sigstore Rekor v2 client, types, and verification library for Go
License:        Apache-2.0
URL:            https://github.com/sigstore/rekor-tiles
#!RemoteAsset:  sha256:ea669fde3b4d1142ec854dfb503e222fdbea713727e9d6fbdcbbb28ddbfc7b49
Source0:        https://github.com/sigstore/rekor-tiles/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/cyberphone/json-canonicalization)
BuildRequires:  go(github.com/go-test/deep)
BuildRequires:  go(github.com/grpc-ecosystem/grpc-gateway/v2)
BuildRequires:  go(github.com/sigstore/protobuf-specs)
BuildRequires:  go(github.com/sigstore/sigstore)
BuildRequires:  go(github.com/spf13/viper)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/tink-crypto/tink-go/v2)
BuildRequires:  go(github.com/transparency-dev/formats)
BuildRequires:  go(github.com/transparency-dev/merkle)
BuildRequires:  go(github.com/transparency-dev/tessera)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(google.golang.org/genproto)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/cyberphone/json-canonicalization)
Requires:       go(github.com/grpc-ecosystem/grpc-gateway/v2)
Requires:       go(github.com/sigstore/protobuf-specs)
Requires:       go(github.com/sigstore/sigstore)
Requires:       go(github.com/spf13/viper)
Requires:       go(github.com/tink-crypto/tink-go/v2)
Requires:       go(github.com/transparency-dev/formats)
Requires:       go(github.com/transparency-dev/merkle)
Requires:       go(github.com/transparency-dev/tessera)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/mod)
Requires:       go(google.golang.org/genproto)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)

%description
github.com/sigstore/rekor-tiles/v2 provides Go protobuf, note, read and write
client, and verification packages for tile-backed Rekor v2 transparency logs.

%prep -a
rm -rf cmd config docs internal/cli internal/server internal/tessera pkg/types/identity_v1 tests

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
