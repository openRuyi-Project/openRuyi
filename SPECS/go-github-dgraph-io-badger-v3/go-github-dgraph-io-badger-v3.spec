# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           badger
%define go_import_path  github.com/dgraph-io/badger/v3

Name:           go-github-dgraph-io-badger-v3
Version:        3.2103.2
Release:        %autorelease
Summary:        Go library for github.com/dgraph-io/badger/v3
License:        Apache-2.0
URL:            https://github.com/dgraph-io/badger
#!RemoteAsset:  sha256:52e874cfa60f098915ab40ea0d4f34415c4065bb6b7ca586e3c3ae662c4d76ba
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Legacy formatting args trigger Go vet; TestProtosRegenerate requires protoc/gogo plugins.
BuildOption(check):  -vet=off -timeout 30m -skip '^TestProtosRegenerate$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/cespare/xxhash)
BuildRequires:  go(github.com/dgraph-io/ristretto)
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/gogo/protobuf)
BuildRequires:  go(github.com/golang/protobuf)
BuildRequires:  go(github.com/golang/snappy)
BuildRequires:  go(github.com/google/flatbuffers)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.opencensus.io)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/cespare/xxhash)
Requires:       go(github.com/dgraph-io/ristretto)
Requires:       go(github.com/dustin/go-humanize)
Requires:       go(github.com/gogo/protobuf)
Requires:       go(github.com/golang/protobuf)
Requires:       go(github.com/golang/snappy)
Requires:       go(github.com/google/flatbuffers)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/pkg/errors)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/stretchr/testify)
Requires:       go(go.opencensus.io)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sys)

%description
This package provides the Go library source for github.com/dgraph-io/badger/v3.

%files
%doc CHANGELOG.md CONTRIBUTING.md README.md changes.sh
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
