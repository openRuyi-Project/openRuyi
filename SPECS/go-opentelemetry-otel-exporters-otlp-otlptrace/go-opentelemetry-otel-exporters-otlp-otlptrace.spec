# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path go.opentelemetry.io/otel/exporters/otlp

%global go_submodules %{expand:
go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc 1.46.0
go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp 1.46.0
go.opentelemetry.io/otel/exporters/otlp/otlptrace 1.46.0
go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc 1.46.0
go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp 1.46.0
}

Name:           go-opentelemetry-otel-exporters-otlp-otlptrace
Version:        1.46.0
Release:        %autorelease
Summary:        Go library sources for go.opentelemetry.io/otel/exporters/otlp
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-go
# Module: go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc@v1.46.0
#!RemoteAsset:  sha256:8be944d1ff7467e6f3d1f68ed2ff54afabd487a68bc51b9462172981fc1e5c5a
Source0:        https://proxy.golang.org/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc/@v/v1.46.0.zip#/module-0-v1.46.0.zip
# Module: go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp@v1.46.0
#!RemoteAsset:  sha256:dbfd8f9064f5e7dbd19093ecc3cdf0da4c398bc1ac765594a66c3690ad54ecb1
Source1:        https://proxy.golang.org/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp/@v/v1.46.0.zip#/module-1-v1.46.0.zip
# Module: go.opentelemetry.io/otel/exporters/otlp/otlptrace@v1.46.0
#!RemoteAsset:  sha256:9525fcb8bf01543e78e716ae10ff39c2a7181f73924de921402a04e4ba0be7b8
Source2:        https://proxy.golang.org/go.opentelemetry.io/otel/exporters/otlp/otlptrace/@v/v1.46.0.zip#/module-2-v1.46.0.zip
# Module: go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc@v1.46.0
#!RemoteAsset:  sha256:dc5ff4f8efd9bb09577b3a9fbf1d13a50d72692618a4b6202d0274f568f0e441
Source3:        https://proxy.golang.org/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/@v/v1.46.0.zip#/module-3-v1.46.0.zip
# Module: go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp@v1.46.0
#!RemoteAsset:  sha256:f87ca4401bb735a8f70c279e9fa07977d795f49c95d2d7518488614732d5ef55
Source4:        https://proxy.golang.org/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/@v/v1.46.0.zip#/module-4-v1.46.0.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.25.0
BuildRequires:  go-rpm-macros >= 0.4
BuildRequires:  go(github.com/cenkalti/backoff/v5)
BuildRequires:  go(github.com/go-logr/logr)
BuildRequires:  go(github.com/go-logr/logr/funcr)
BuildRequires:  go(github.com/go-logr/logr/testr)
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
# Transitive dependency of go.opentelemetry.io/otel/internal/global (omitted from otel Requires to break bootstrap cycle).
BuildRequires:  go(go.opentelemetry.io/auto/sdk)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/attribute)
BuildRequires:  go(go.opentelemetry.io/otel/codes)
BuildRequires:  go(go.opentelemetry.io/otel/internal/global)
BuildRequires:  go(go.opentelemetry.io/otel/metric)
BuildRequires:  go(go.opentelemetry.io/otel/sdk)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/instrumentation)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/metric)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/metric/metricdata)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/metric/metricdata/metricdatatest)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/resource)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/trace)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/trace/tracetest)
BuildRequires:  go(go.opentelemetry.io/otel/semconv/v1.43.0)
BuildRequires:  go(go.opentelemetry.io/otel/semconv/v1.43.0/otelconv)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(go.opentelemetry.io/proto/otlp/collector/metrics/v1)
BuildRequires:  go(go.opentelemetry.io/proto/otlp/collector/trace/v1)
BuildRequires:  go(go.opentelemetry.io/proto/otlp/common/v1)
BuildRequires:  go(go.opentelemetry.io/proto/otlp/metrics/v1)
BuildRequires:  go(go.opentelemetry.io/proto/otlp/resource/v1)
BuildRequires:  go(go.opentelemetry.io/proto/otlp/trace/v1)
BuildRequires:  go(go.uber.org/goleak)
BuildRequires:  go(google.golang.org/genproto/googleapis/rpc)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/grpc/backoff)
BuildRequires:  go(google.golang.org/grpc/codes)
BuildRequires:  go(google.golang.org/grpc/credentials)
BuildRequires:  go(google.golang.org/grpc/credentials/insecure)
BuildRequires:  go(google.golang.org/grpc/encoding/gzip)
BuildRequires:  go(google.golang.org/grpc/metadata)
BuildRequires:  go(google.golang.org/grpc/status)
BuildRequires:  go(google.golang.org/protobuf/encoding/protojson)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/types/known/durationpb)

Requires:       go(github.com/cenkalti/backoff/v5)
Requires:       go(go.opentelemetry.io/auto/sdk)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/attribute)
Requires:       go(go.opentelemetry.io/otel/codes)
Requires:       go(go.opentelemetry.io/otel/internal/global)
Requires:       go(go.opentelemetry.io/otel/metric)
Requires:       go(go.opentelemetry.io/otel/sdk)
Requires:       go(go.opentelemetry.io/otel/sdk/instrumentation)
Requires:       go(go.opentelemetry.io/otel/sdk/metric)
Requires:       go(go.opentelemetry.io/otel/sdk/metric/metricdata)
Requires:       go(go.opentelemetry.io/otel/sdk/resource)
Requires:       go(go.opentelemetry.io/otel/sdk/trace)
Requires:       go(go.opentelemetry.io/otel/sdk/trace/tracetest)
Requires:       go(go.opentelemetry.io/otel/semconv/v1.43.0)
Requires:       go(go.opentelemetry.io/otel/semconv/v1.43.0/otelconv)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(go.opentelemetry.io/proto/otlp/collector/metrics/v1)
Requires:       go(go.opentelemetry.io/proto/otlp/collector/trace/v1)
Requires:       go(go.opentelemetry.io/proto/otlp/common/v1)
Requires:       go(go.opentelemetry.io/proto/otlp/metrics/v1)
Requires:       go(go.opentelemetry.io/proto/otlp/resource/v1)
Requires:       go(go.opentelemetry.io/proto/otlp/trace/v1)
Requires:       go(google.golang.org/genproto/googleapis/rpc)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/grpc/backoff)
Requires:       go(google.golang.org/grpc/codes)
Requires:       go(google.golang.org/grpc/credentials)
Requires:       go(google.golang.org/grpc/credentials/insecure)
Requires:       go(google.golang.org/grpc/encoding/gzip)
Requires:       go(google.golang.org/grpc/metadata)
Requires:       go(google.golang.org/grpc/status)
Requires:       go(google.golang.org/protobuf/encoding/protojson)
Requires:       go(google.golang.org/protobuf/proto)

%description
Go library sources for the following independently versioned modules:
- go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc v1.46.0
- go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp v1.46.0
- go.opentelemetry.io/otel/exporters/otlp/otlptrace v1.46.0
- go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc v1.46.0
- go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp v1.46.0

%check -p
# Stage the system go.opentelemetry.io/otel tree into %{_builddir}/go/src so
# GOPATH-mode tests share one root with go.opentelemetry.io/otel/internal/global.
mkdir -p %{_builddir}/go/src/go.opentelemetry.io
cp -a %{go_sys_gopath}/go.opentelemetry.io/otel %{_builddir}/go/src/go.opentelemetry.io/
rm -rf %{_builddir}/go/src/%{go_import_path}

%files
%license _go_licenses/*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
