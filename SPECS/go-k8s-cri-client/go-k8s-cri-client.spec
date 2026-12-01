# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           cri-client
%define go_import_path  k8s.io/cri-client

Name:           go-k8s-cri-client
Version:        0.37.0
Release:        %autorelease
Summary:        Kubernetes Container Runtime Interface (CRI) gRPC client library
License:        Apache-2.0
URL:            https://github.com/kubernetes/cri-client
#!RemoteAsset:  sha256:207803008b21969abf7199ca00b05960051e933830d89dfd18188210f0b84acb
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/Microsoft/go-winio)
BuildRequires:  go(github.com/fsnotify/fsnotify)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/sdk)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(k8s.io/component-base)
BuildRequires:  go(k8s.io/cri-api)
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/utils)

Provides:       go(k8s.io/cri-client) = %{version}

Requires:       go(github.com/Microsoft/go-winio)
Requires:       go(github.com/fsnotify/fsnotify)
Requires:       go(go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/sdk)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(golang.org/x/sys)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)
Requires:       go(k8s.io/component-base)
Requires:       go(k8s.io/cri-api)
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/utils)

%description
k8s.io/cri-client provides the Kubernetes CRI remote runtime and image service
client implementations.

%files
%doc CONTRIBUTING.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
