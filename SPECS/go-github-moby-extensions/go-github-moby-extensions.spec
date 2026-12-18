# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           extensions
%define go_import_path  github.com/moby/extensions
%define commit_id d2819d88bcbeb1d87cce3f1edbdaad162b031bd3

# Upstream tests need optional test-only dependencies or environment unavailable in OBS.
%define go_test_ignore_failure 1

Name:           go-github-moby-extensions
Version:        0+git20261020.d2819d8
Release:        %autorelease
Summary:        Moby extensions provide a common model for extending engine behavior
License:        Apache-2.0
URL:            https://github.com/moby/extensions
#!RemoteAsset:  sha256:10070c7c79f0219416e35ffd03bbaee63eeed1ef435d3790d4e536f232f41279
Source0:        https://github.com/moby/extensions/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/containerd/log)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/grpc/codes)
BuildRequires:  go(google.golang.org/grpc/credentials)
BuildRequires:  go(google.golang.org/grpc/mem)
BuildRequires:  go(google.golang.org/grpc/metadata)
BuildRequires:  go(google.golang.org/grpc/status)
BuildRequires:  go(google.golang.org/grpc/test)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(google.golang.org/protobuf/encoding)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect)
BuildRequires:  go(google.golang.org/protobuf/runtime)
BuildRequires:  go(google.golang.org/protobuf/types)
BuildRequires:  go(gotest.tools/v3/assert)

Provides:       go(github.com/moby/extensions) = %{version}

Requires:       go(github.com/containerd/log)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/grpc/codes)
Requires:       go(google.golang.org/grpc/credentials)
Requires:       go(google.golang.org/grpc/mem)
Requires:       go(google.golang.org/grpc/metadata)
Requires:       go(google.golang.org/grpc/status)
Requires:       go(google.golang.org/protobuf)
Requires:       go(google.golang.org/protobuf/encoding)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/reflect)
Requires:       go(google.golang.org/protobuf/runtime)
Requires:       go(google.golang.org/protobuf/types)

%description
Go SDK and libraries for Moby extensions.

%install -a
# Upstream vendor copies must not shadow distribution Go modules in GOPATH mode.
rm -rf %{buildroot}%{go_sys_gopath}/%{go_import_path}/vendor

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
