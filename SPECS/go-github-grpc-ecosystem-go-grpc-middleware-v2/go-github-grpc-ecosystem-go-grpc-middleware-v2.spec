# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1

# Common installation root for the independently versioned v2 and
# providers/prometheus modules. Their import paths are listed below.
%global go_import_path github.com/grpc-ecosystem/go-grpc-middleware

%global go_submodules %{expand:
github.com/grpc-ecosystem/go-grpc-middleware/providers/prometheus 1.1.1
github.com/grpc-ecosystem/go-grpc-middleware/v2 2.3.4
}

Name:           go-github-grpc-ecosystem-go-grpc-middleware-v2
Version:        2.3.4
Release:        %autorelease
Summary:        Go library sources for github.com/grpc-ecosystem/go-grpc-middleware
License:        Apache-2.0
URL:            https://github.com/grpc-ecosystem/go-grpc-middleware
# Module: github.com/grpc-ecosystem/go-grpc-middleware/providers/prometheus@v1.1.1
#!RemoteAsset:  sha256:c38203052fd75fb5239320f14c145db17fb2d54e2302498f1e9ed3695892ade6
Source0:        https://proxy.golang.org/github.com/grpc-ecosystem/go-grpc-middleware/providers/prometheus/@v/v1.1.1.zip#/module-0-v1.1.1.zip
# Module: github.com/grpc-ecosystem/go-grpc-middleware/v2@v2.3.4
#!RemoteAsset:  sha256:10ffaa39d2c571c4b279b303a37e78c1f297a8f090c7e1de15d64054c2ec7ef0
Source1:        https://proxy.golang.org/github.com/grpc-ecosystem/go-grpc-middleware/v2/@v/v2.3.4.zip#/module-1-v2.3.4.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.24.0
BuildRequires:  go-rpm-macros >= 0.4
BuildRequires:  go(buf.build/gen/go/bufbuild/protovalidate/protocolbuffers/go/buf/validate)
BuildRequires:  go(buf.build/go/protovalidate)
BuildRequires:  go(github.com/prometheus/client_golang/prometheus)
BuildRequires:  go(github.com/prometheus/client_golang/prometheus/promhttp)
BuildRequires:  go(github.com/prometheus/client_golang/prometheus/testutil)
BuildRequires:  go(github.com/prometheus/client_model/go)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(github.com/stretchr/testify/suite)
BuildRequires:  go(golang.org/x/net/trace)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/grpc/codes)
BuildRequires:  go(google.golang.org/grpc/credentials)
BuildRequires:  go(google.golang.org/grpc/credentials/insecure)
BuildRequires:  go(google.golang.org/grpc/credentials/oauth)
BuildRequires:  go(google.golang.org/grpc/metadata)
BuildRequires:  go(google.golang.org/grpc/peer)
BuildRequires:  go(google.golang.org/grpc/reflection)
BuildRequires:  go(google.golang.org/grpc/status)
BuildRequires:  go(google.golang.org/grpc/test/bufconn)
BuildRequires:  go(google.golang.org/protobuf/encoding/protojson)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect/protoreflect)
BuildRequires:  go(google.golang.org/protobuf/runtime/protoimpl)
BuildRequires:  go(google.golang.org/protobuf/types/descriptorpb)

Requires:       go(buf.build/gen/go/bufbuild/protovalidate/protocolbuffers/go/buf/validate)
Requires:       go(buf.build/go/protovalidate)
Requires:       go(github.com/prometheus/client_golang/prometheus)
Requires:       go(github.com/stretchr/testify/suite)
Requires:       go(golang.org/x/net/trace)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/grpc/codes)
Requires:       go(google.golang.org/grpc/credentials)
Requires:       go(google.golang.org/grpc/credentials/insecure)
Requires:       go(google.golang.org/grpc/metadata)
Requires:       go(google.golang.org/grpc/peer)
Requires:       go(google.golang.org/grpc/reflection)
Requires:       go(google.golang.org/grpc/status)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/reflect/protoreflect)
Requires:       go(google.golang.org/protobuf/runtime/protoimpl)

%description
Go library sources for the following independently versioned modules:
- github.com/grpc-ecosystem/go-grpc-middleware/providers/prometheus v1.1.1
- github.com/grpc-ecosystem/go-grpc-middleware/v2 v2.3.4

%files
%license _go_licenses/*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
