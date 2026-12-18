# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tessera
%define go_import_path  github.com/transparency-dev/tessera

Name:           go-github-transparency-dev-tessera
Version:        1.0.4
Release:        %autorelease
Summary:        Tile-based verifiable transparency log library for Go
License:        Apache-2.0
URL:            https://github.com/transparency-dev/tessera
#!RemoteAsset:  sha256:0eba140267f07db6ff10ca83a792d305be395895f27e6837d3302b285f1c373a
Source0:        https://github.com/transparency-dev/tessera/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(cloud.google.com/go)
BuildRequires:  go(cloud.google.com/go/storage)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2)
BuildRequires:  go(github.com/aws/smithy-go)
BuildRequires:  go(github.com/cenkalti/backoff/v5)
BuildRequires:  go(github.com/go-sql-driver/mysql)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/hashicorp/golang-lru/v2)
BuildRequires:  go(github.com/transparency-dev/formats)
BuildRequires:  go(github.com/transparency-dev/merkle)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(google.golang.org/api)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(k8s.io/klog/v2)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(cloud.google.com/go)
Requires:       go(cloud.google.com/go/storage)
Requires:       go(github.com/aws/aws-sdk-go-v2)
Requires:       go(github.com/aws/smithy-go)
Requires:       go(github.com/cenkalti/backoff/v5)
Requires:       go(github.com/go-sql-driver/mysql)
Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/hashicorp/golang-lru/v2)
Requires:       go(github.com/transparency-dev/formats)
Requires:       go(github.com/transparency-dev/merkle)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/exp)
Requires:       go(golang.org/x/mod)
Requires:       go(golang.org/x/sync)
Requires:       go(google.golang.org/api)
Requires:       go(google.golang.org/grpc)
Requires:       go(k8s.io/klog/v2)

%description
github.com/transparency-dev/tessera provides a Go library implementing C2SP
tlog-tiles verifiable append-only transparency logs.

%prep -a
rm -rf cmd deployment docs integration internal/hammer storage/gcp storage/posix/antispam

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
