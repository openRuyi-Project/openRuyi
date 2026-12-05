# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Kimmy <yucheng.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           grpc-gateway
%define go_import_path  github.com/grpc-ecosystem/grpc-gateway/v2

Name:           go-github-grpc-ecosystem-grpc-gateway-v2
Version:        2.34.0
Release:        %autorelease
Summary:        gRPC to JSON proxy generator for Go
License:        BSD-3-Clause
URL:            https://github.com/grpc-ecosystem/grpc-gateway
#!RemoteAsset:  sha256:59fe2f2c366ee75af803a3d9044fa2363a026211cb6fa582d2b80289eebf1c8b
Source0:        https://github.com/grpc-ecosystem/grpc-gateway/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# go-yaml v4 reports a line range instead of a single line for invalid YAML.
Patch2000:      2000-relax-invalid-yaml-error-assertions.patch

# OBS also tests the separate examples module in GOPATH mode.
BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/go-openapi/errors)
BuildRequires:  go(github.com/go-openapi/runtime)
BuildRequires:  go(github.com/go-openapi/runtime/client)
BuildRequires:  go(github.com/go-openapi/strfmt)
BuildRequires:  go(github.com/go-openapi/swag)
BuildRequires:  go(github.com/go-openapi/validate)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/oapi-codegen/runtime)
BuildRequires:  go(github.com/rogpeppe/fastuuid)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/stdout/stdouttrace)
BuildRequires:  go(go.opentelemetry.io/otel/propagation)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/trace)
BuildRequires:  go(go.yaml.in/yaml/v4)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(google.golang.org/genproto/googleapis)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/grpc/codes)
BuildRequires:  go(google.golang.org/grpc/credentials)
BuildRequires:  go(google.golang.org/grpc/grpclog)
BuildRequires:  go(google.golang.org/grpc/health)
BuildRequires:  go(google.golang.org/grpc/metadata)
BuildRequires:  go(google.golang.org/grpc/status)
BuildRequires:  go(google.golang.org/protobuf/compiler)
BuildRequires:  go(google.golang.org/protobuf/encoding)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect)
BuildRequires:  go(google.golang.org/protobuf/runtime)
BuildRequires:  go(google.golang.org/protobuf/testing)
BuildRequires:  go(google.golang.org/protobuf/types)

# No importable Go package is installed at this path, so the macro does not generate it.
Provides:       go(github.com/grpc-ecosystem/grpc-gateway/v2) = %{version}

Requires:       go(go.yaml.in/yaml/v4)
Requires:       go(golang.org/x/text)
Requires:       go(google.golang.org/genproto/googleapis)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/grpc/codes)
Requires:       go(google.golang.org/grpc/grpclog)
Requires:       go(google.golang.org/grpc/health)
Requires:       go(google.golang.org/grpc/metadata)
Requires:       go(google.golang.org/grpc/status)
Requires:       go(google.golang.org/protobuf/compiler)
Requires:       go(google.golang.org/protobuf/encoding)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/reflect)
Requires:       go(google.golang.org/protobuf/runtime)
Requires:       go(google.golang.org/protobuf/types)

%description
This package provides gRPC to JSON reverse proxy generation support for Go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
