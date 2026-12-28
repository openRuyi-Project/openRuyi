# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path go.opentelemetry.io/contrib

%global go_submodules %{expand:
go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc 0.69.0
go.opentelemetry.io/contrib/instrumentation/net/http/httptrace/otelhttptrace 0.69.0
go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp 0.69.0
}

Name:           go-opentelemetry-contrib
Version:        0.69.0
Release:        %autorelease
Summary:        Go library sources for go.opentelemetry.io/contrib
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-go-contrib
# Module: go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc@v0.69.0
#!RemoteAsset:  sha256:585897bc2aa280a9bc3dd2fb49ba36bf77590c212b4fbc57f230b17f461c34d6
Source0:        https://proxy.golang.org/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/@v/v0.69.0.zip#/module-0-v0.69.0.zip
# Module: go.opentelemetry.io/contrib/instrumentation/net/http/httptrace/otelhttptrace@v0.69.0
#!RemoteAsset:  sha256:e3b7cf115c38a13d624b729013a865f79087c149d653c6da54e3adc2aa54db10
Source1:        https://proxy.golang.org/go.opentelemetry.io/contrib/instrumentation/net/http/httptrace/otelhttptrace/@v/v0.69.0.zip#/module-1-v0.69.0.zip
# Module: go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp@v0.69.0
#!RemoteAsset:  sha256:6f2e1d300fe09d55ef13886efa33b06e9bcbd4d5f04f0014b0a2871402a28a28
Source2:        https://proxy.golang.org/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/@v/v0.69.0.zip#/module-2-v0.69.0.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.25.0
BuildRequires:  go-rpm-macros >= 0.4
BuildRequires:  go(github.com/felixge/httpsnoop)
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
# Transitive dependency of go.opentelemetry.io/otel/internal/global (omitted from otel Requires to break bootstrap cycle).
BuildRequires:  go(go.opentelemetry.io/auto/sdk)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/attribute)
BuildRequires:  go(go.opentelemetry.io/otel/baggage)
BuildRequires:  go(go.opentelemetry.io/otel/codes)
BuildRequires:  go(go.opentelemetry.io/otel/metric)
BuildRequires:  go(go.opentelemetry.io/otel/metric/embedded)
BuildRequires:  go(go.opentelemetry.io/otel/metric/noop)
BuildRequires:  go(go.opentelemetry.io/otel/propagation)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/instrumentation)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/metric)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/metric/metricdata)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/metric/metricdata/metricdatatest)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/trace)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/trace/tracetest)
BuildRequires:  go(go.opentelemetry.io/otel/semconv/v1.37.0)
BuildRequires:  go(go.opentelemetry.io/otel/semconv/v1.37.0/rpcconv)
BuildRequires:  go(go.opentelemetry.io/otel/semconv/v1.41.0)
BuildRequires:  go(go.opentelemetry.io/otel/semconv/v1.41.0/httpconv)
BuildRequires:  go(go.opentelemetry.io/otel/semconv/v1.41.0/rpcconv)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(go.opentelemetry.io/otel/trace/noop)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/grpc/codes)
BuildRequires:  go(google.golang.org/grpc/credentials/insecure)
BuildRequires:  go(google.golang.org/grpc/grpclog)
BuildRequires:  go(google.golang.org/grpc/interop/grpc_testing)
BuildRequires:  go(google.golang.org/grpc/metadata)
BuildRequires:  go(google.golang.org/grpc/peer)
BuildRequires:  go(google.golang.org/grpc/stats)
BuildRequires:  go(google.golang.org/grpc/status)
BuildRequires:  go(google.golang.org/grpc/test/bufconn)
BuildRequires:  go(google.golang.org/protobuf/proto)

# Keep the umbrella virtual provide used by existing openRuyi consumers.
Provides:       go(go.opentelemetry.io/contrib) = %{version}

Requires:       go(github.com/felixge/httpsnoop)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/attribute)
Requires:       go(go.opentelemetry.io/otel/baggage)
Requires:       go(go.opentelemetry.io/otel/codes)
Requires:       go(go.opentelemetry.io/otel/metric)
Requires:       go(go.opentelemetry.io/otel/propagation)
Requires:       go(go.opentelemetry.io/otel/semconv/v1.37.0)
Requires:       go(go.opentelemetry.io/otel/semconv/v1.37.0/rpcconv)
Requires:       go(go.opentelemetry.io/otel/semconv/v1.41.0)
Requires:       go(go.opentelemetry.io/otel/semconv/v1.41.0/httpconv)
Requires:       go(go.opentelemetry.io/otel/semconv/v1.41.0/rpcconv)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/grpc/codes)
Requires:       go(google.golang.org/grpc/grpclog)
Requires:       go(google.golang.org/grpc/interop/grpc_testing)
Requires:       go(google.golang.org/grpc/metadata)
Requires:       go(google.golang.org/grpc/stats)
Requires:       go(google.golang.org/grpc/status)
Requires:       go(google.golang.org/protobuf/proto)

%description
Go library sources for the following independently versioned modules:
- go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc v0.69.0
- go.opentelemetry.io/contrib/instrumentation/net/http/httptrace/otelhttptrace v0.69.0
- go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp v0.69.0

%check -p
# TestWithSpanNameFormatter expects Go 1.22+ ServeMux pattern matching;
# GOPATH mode (GO111MODULE=off) defaults to httpmuxgo121=1.
export GODEBUG="${GODEBUG:+${GODEBUG},}httpmuxgo121=0"

%files
%license _go_licenses/*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
