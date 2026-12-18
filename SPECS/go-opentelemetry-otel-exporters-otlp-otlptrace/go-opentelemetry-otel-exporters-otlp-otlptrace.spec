# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           otlptrace
%define go_import_path  go.opentelemetry.io/otel/exporters/otlp
%global go2spec_combine 1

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
Summary:        OTLP trace exporter abstractions for OpenTelemetry Go
License:        Apache-2.0 OR BSD-3-Clause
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

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/cenkalti/backoff/v5)
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/attribute)
BuildRequires:  go(go.opentelemetry.io/otel/codes)
BuildRequires:  go(go.opentelemetry.io/otel/internal/global)
BuildRequires:  go(go.opentelemetry.io/otel/metric)
BuildRequires:  go(go.opentelemetry.io/otel/sdk)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/instrumentation)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/metric)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/metric/metricdata)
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
Requires:       go(github.com/cenkalti/backoff/v5)
Requires:       go(github.com/google/go-cmp/cmp)
Requires:       go(github.com/stretchr/testify/assert)
Requires:       go(github.com/stretchr/testify/require)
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

Provides:       go(go.opentelemetry.io/otel/exporters/otlp/otlptrace) = 1.46.0
Provides:       go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc) = 1.46.0
Provides:       go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp) = 1.46.0
Provides:       go(go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc) = 1.46.0
Provides:       go(go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp) = 1.46.0

%description
OTLP trace exporter abstractions and gRPC and HTTP exporters for OpenTelemetry Go.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc"
cp -a "module-0/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc@v1.46.0/." "gopath/src/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc/"
install -D -p -m 0644 "module-0/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc@v1.46.0/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp"
cp -a "module-1/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp@v1.46.0/." "gopath/src/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp/"
install -D -p -m 0644 "module-1/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp@v1.46.0/LICENSE" "licenses/module-1/LICENSE"

unzip -q "%{SOURCE2}" -d module-2
mkdir -p "gopath/src/go.opentelemetry.io/otel/exporters/otlp/otlptrace"
cp -a "module-2/go.opentelemetry.io/otel/exporters/otlp/otlptrace@v1.46.0/." "gopath/src/go.opentelemetry.io/otel/exporters/otlp/otlptrace/"
install -D -p -m 0644 "module-2/go.opentelemetry.io/otel/exporters/otlp/otlptrace@v1.46.0/LICENSE" "licenses/module-2/LICENSE"

unzip -q "%{SOURCE3}" -d module-3
mkdir -p "gopath/src/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc"
cp -a "module-3/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc@v1.46.0/." "gopath/src/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/"
install -D -p -m 0644 "module-3/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc@v1.46.0/LICENSE" "licenses/module-3/LICENSE"

unzip -q "%{SOURCE4}" -d module-4
mkdir -p "gopath/src/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp"
cp -a "module-4/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp@v1.46.0/." "gopath/src/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/"
install -D -p -m 0644 "module-4/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp@v1.46.0/LICENSE" "licenses/module-4/LICENSE"

%build

%install
export GO111MODULE=off GOWORK=off GOTOOLCHAIN=local GOFLAGS= GOEXPERIMENT=
export GOPROXY=off GOSUMDB=off
mkdir -p "%{buildroot}%{go_sys_gopath}/%{go_import_path}"
cp -a "gopath/src/%{go_import_path}/." "%{buildroot}%{go_sys_gopath}/%{go_import_path}/"
%go_generate_provides -i %{go_import_path} -v %{version}

%check
export GO111MODULE=off GOWORK=off GOTOOLCHAIN=local GOFLAGS= GOEXPERIMENT=
export GOPROXY=off GOSUMDB=off
export GOPATH="$PWD/gopath:%{gopath}"
export GOCACHE="$PWD/.gocache"
packages=$(%{__go} list -e "%{go_import_path}/...")
packages=$(echo "$packages" | grep -v -x -E 'go\.opentelemetry\.io/otel/exporters/otlp(/.*)?' || test $? -eq 1)
if [ -n "$packages" ]; then
  %{__go} test %{go_test_flags_default} $packages
fi

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
