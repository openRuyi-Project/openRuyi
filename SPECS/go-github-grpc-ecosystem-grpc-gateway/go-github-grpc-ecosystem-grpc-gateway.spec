# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Kimmy <yucheng.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           grpc-gateway
%define go_import_path  github.com/grpc-ecosystem/grpc-gateway

Name:           go-github-grpc-ecosystem-grpc-gateway
Version:        2.27.7
Release:        %autorelease
Summary:        gRPC to JSON proxy generator following the gRPC HTTP spec
License:        BSD-3-Clause
URL:            https://github.com/grpc-ecosystem/grpc-gateway
#!RemoteAsset:  sha256:1d4f949bf463e324632653082012dba2d4b25e58e70584fedbdad7a626e2d445
Source0:        https://github.com/grpc-ecosystem/grpc-gateway/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Go vet rejects the string format used for extension slices.
Patch2000:      2000-format-extension-slices-in-tests.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/antihax/optional)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/rogpeppe/fastuuid)
BuildRequires:  go(go.yaml.in/yaml/v3)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(google.golang.org/genproto/googleapis/api)
BuildRequires:  go(google.golang.org/genproto/googleapis/rpc)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/grpc/codes)
BuildRequires:  go(google.golang.org/grpc/connectivity)
BuildRequires:  go(google.golang.org/grpc/credentials)
BuildRequires:  go(google.golang.org/grpc/grpclog)
BuildRequires:  go(google.golang.org/grpc/health)
BuildRequires:  go(google.golang.org/grpc/metadata)
BuildRequires:  go(google.golang.org/grpc/status)
BuildRequires:  go(google.golang.org/protobuf/compiler/protogen)
BuildRequires:  go(google.golang.org/protobuf/encoding)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect)
BuildRequires:  go(google.golang.org/protobuf/runtime)
BuildRequires:  go(google.golang.org/protobuf/testing/protocmp)
BuildRequires:  go(google.golang.org/protobuf/types)

Provides:       go(github.com/grpc-ecosystem/grpc-gateway) = %{version}

Requires:       go(github.com/antihax/optional)
Requires:       go(github.com/rogpeppe/fastuuid)
Requires:       go(go.yaml.in/yaml/v3)
Requires:       go(golang.org/x/oauth2)
Requires:       go(golang.org/x/text)
Requires:       go(google.golang.org/genproto/googleapis/api)
Requires:       go(google.golang.org/genproto/googleapis/rpc)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/grpc/codes)
Requires:       go(google.golang.org/grpc/connectivity)
Requires:       go(google.golang.org/grpc/credentials)
Requires:       go(google.golang.org/grpc/grpclog)
Requires:       go(google.golang.org/grpc/health)
Requires:       go(google.golang.org/grpc/metadata)
Requires:       go(google.golang.org/grpc/status)
Requires:       go(google.golang.org/protobuf/compiler/protogen)
Requires:       go(google.golang.org/protobuf/encoding)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/reflect)
Requires:       go(google.golang.org/protobuf/runtime)
Requires:       go(google.golang.org/protobuf/types)

%description
The gRPC-Gateway is a plugin of the Google protocol buffers compiler
protoc. It reads protobuf
service definitions and generates a reverse-proxy server which
translates a RESTful HTTP API into gRPC. This server is generated according to the
google.api.http annotations in your service definitions.
This helps you provide your APIs in both gRPC and RESTful style at the
same time.

%files
%doc README*
%license LICENSE*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
