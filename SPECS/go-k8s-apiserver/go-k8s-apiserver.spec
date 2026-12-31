# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           apiserver
%define go_import_path  k8s.io/apiserver

Name:           go-k8s-apiserver
Version:        0.37.0
Release:        %autorelease
Summary:        Kubernetes API server libraries
License:        Apache-2.0
URL:            https://github.com/kubernetes/apiserver
#!RemoteAsset:  sha256:4072ddd0ba390dac01f57111dbf6435c6875d819c25d99f39bb1fcdd3cfc397c
Source0:        https://github.com/kubernetes/apiserver/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
# Shared OpenAPI test fixture omitted from standalone staging repositories.
#!RemoteAsset:  sha256:956ddae3b12acc08a715aea0411a168a36d5989b3e7185deeb6bf46b7dac19cf
Source1:        https://github.com/kubernetes/kubernetes/archive/refs/tags/v1.37.0.tar.gz#/kubernetes-1.37.0.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Preserve timestamp parsing for stored CEL expressions.
Patch1000:      1000-restore-legacy-cel-timestamp-parsing.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/blang/semver/v4)
BuildRequires:  go(github.com/coreos/go-oidc)
BuildRequires:  go(github.com/coreos/go-systemd/v22)
BuildRequires:  go(github.com/emicklei/go-restful/v3)
BuildRequires:  go(github.com/fsnotify/fsnotify)
BuildRequires:  go(github.com/go-logr/logr)
BuildRequires:  go(github.com/go-openapi/jsonreference)
BuildRequires:  go(github.com/google/cel-go) >= 0.30.0
BuildRequires:  go(github.com/google/gnostic-models)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/gorilla/websocket)
BuildRequires:  go(github.com/grpc-ecosystem/go-grpc-middleware/providers/prometheus)
BuildRequires:  go(github.com/munnerz/goautoneg)
BuildRequires:  go(github.com/mxk/go-flowrate)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.etcd.io/etcd/api/v3)
BuildRequires:  go(go.etcd.io/etcd/client/pkg/v3)
BuildRequires:  go(go.etcd.io/etcd/client/v3)
BuildRequires:  go(go.etcd.io/etcd/server/v3)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc)
BuildRequires:  go(go.opentelemetry.io/otel/metric)
BuildRequires:  go(go.opentelemetry.io/otel/sdk)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(go.uber.org/zap)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(google.golang.org/genproto/googleapis/api)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(gopkg.in/evanphx/json-patch.v4)
BuildRequires:  go(gopkg.in/go-jose/go-jose.v2)
BuildRequires:  go(gopkg.in/natefinch/lumberjack.v2)
BuildRequires:  go(k8s.io/api) >= 0.37.0
BuildRequires:  go(k8s.io/apimachinery) >= 0.37.0
BuildRequires:  go(k8s.io/client-go) >= 0.37.0
BuildRequires:  go(k8s.io/component-base)
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/kms)
BuildRequires:  go(k8s.io/kube-openapi)
BuildRequires:  go(k8s.io/streaming)
BuildRequires:  go(k8s.io/utils)
BuildRequires:  go(sigs.k8s.io/apiserver-network-proxy/konnectivity-client)
BuildRequires:  go(sigs.k8s.io/json)
BuildRequires:  go(sigs.k8s.io/randfill)
BuildRequires:  go(sigs.k8s.io/structured-merge-diff/v6)
BuildRequires:  go(sigs.k8s.io/yaml)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/blang/semver/v4)
Requires:       go(github.com/coreos/go-oidc)
Requires:       go(github.com/coreos/go-systemd/v22)
Requires:       go(github.com/emicklei/go-restful/v3)
Requires:       go(github.com/fsnotify/fsnotify)
Requires:       go(github.com/google/cel-go) >= 0.30.0
Requires:       go(github.com/google/gnostic-models)
Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/gorilla/websocket)
Requires:       go(github.com/grpc-ecosystem/go-grpc-middleware/providers/prometheus)
Requires:       go(github.com/munnerz/goautoneg)
Requires:       go(github.com/mxk/go-flowrate)
Requires:       go(github.com/spf13/pflag)
Requires:       go(github.com/stretchr/testify)
Requires:       go(go.etcd.io/etcd/api/v3)
Requires:       go(go.etcd.io/etcd/client/pkg/v3)
Requires:       go(go.etcd.io/etcd/client/v3)
Requires:       go(go.etcd.io/etcd/server/v3)
Requires:       go(go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc)
Requires:       go(go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc)
Requires:       go(go.opentelemetry.io/otel/metric)
Requires:       go(go.opentelemetry.io/otel/sdk)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(go.uber.org/zap)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/text)
Requires:       go(golang.org/x/time)
Requires:       go(google.golang.org/genproto/googleapis/api)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)
Requires:       go(gopkg.in/evanphx/json-patch.v4)
Requires:       go(gopkg.in/go-jose/go-jose.v2)
Requires:       go(gopkg.in/natefinch/lumberjack.v2)
Requires:       go(k8s.io/api) >= 0.37.0
Requires:       go(k8s.io/apimachinery) >= 0.37.0
Requires:       go(k8s.io/client-go) >= 0.37.0
Requires:       go(k8s.io/component-base)
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/kms)
Requires:       go(k8s.io/kube-openapi)
Requires:       go(k8s.io/streaming)
Requires:       go(k8s.io/utils)
Requires:       go(sigs.k8s.io/apiserver-network-proxy/konnectivity-client)
Requires:       go(sigs.k8s.io/json)
Requires:       go(sigs.k8s.io/randfill)
Requires:       go(sigs.k8s.io/structured-merge-diff/v6)
Requires:       go(sigs.k8s.io/yaml)

%description
These libraries provide the shared Kubernetes API server implementation
and infrastructure.

%check -p
install -d %{_builddir}/api/openapi-spec
tar -xOf %{SOURCE1} kubernetes-1.37.0/api/openapi-spec/swagger.json \
    > %{_builddir}/api/openapi-spec/swagger.json
export GODEBUG=asynctimerchan=0,httpmuxgo121=0

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
