# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           konnectivity-client
%define go_import_path  sigs.k8s.io/apiserver-network-proxy
# Integration tests require a kind cluster, prebuilt images, and unrestricted
# network behavior that is unavailable in the OBS build environment.
%define go_test_exclude_glob %{shrink:
    %{go_import_path}/e2e*
    %{go_import_path}/tests*
}

Name:           go-k8s-sigs-apiserver-network-proxy-konnectivity-client
Version:        0.34.0
Release:        %autorelease
Summary:        Kubernetes API server network proxy
License:        Apache-2.0
URL:            https://github.com/kubernetes-sigs/apiserver-network-proxy
#!RemoteAsset:  sha256:bf660c8f0f580f8ff1b52eac821bfb233bfd58d32416b133a6d75644288cb05f
Source0:        https://github.com/kubernetes-sigs/apiserver-network-proxy/archive/konnectivity-client/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# https://github.com/kubernetes-sigs/apiserver-network-proxy/commit/99a65280b5ddc82b02a5226f54dcf0f6568f04ef
Patch1000:      1000-fix-test-client-integer-format.patch
# Carry the fake-client capability marker with client-go 0.37.
Patch2000:      2000-preserve-watch-list-client-capability.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/prometheus/client_golang)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.uber.org/goleak)
BuildRequires:  go(go.uber.org/mock)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(k8s.io/api) >= 0.37.0
BuildRequires:  go(k8s.io/apimachinery) >= 0.37.0
BuildRequires:  go(k8s.io/client-go) >= 0.37.0
BuildRequires:  go(k8s.io/component-base)
BuildRequires:  go(k8s.io/component-helpers)
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/utils)

Provides:       go(%{go_import_path}) = %{version}
Provides:       go(%{go_import_path}/konnectivity-client) = %{version}

Requires:       go(github.com/google/uuid)
Requires:       go(github.com/prometheus/client_golang)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)
Requires:       go(go.uber.org/mock)
Requires:       go(golang.org/x/net)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)
Requires:       go(k8s.io/api) >= 0.37.0
Requires:       go(k8s.io/apimachinery) >= 0.37.0
Requires:       go(k8s.io/client-go) >= 0.37.0
Requires:       go(k8s.io/component-base)
Requires:       go(k8s.io/component-helpers)
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/utils)

%description
This package provides the API server network proxy and the Go client library
used by Kubernetes components to connect to it.

%prep -a
# Use the distribution Go modules consistently in this package and consumers.
# Vendored copies create distinct Prometheus and gRPC types in GOPATH mode.
rm -rf vendor

%files
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
