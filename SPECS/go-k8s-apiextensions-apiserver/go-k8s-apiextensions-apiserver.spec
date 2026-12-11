# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           apiextensions-apiserver
%define go_import_path  k8s.io/apiextensions-apiserver

Name:           go-k8s-apiextensions-apiserver
Version:        0.36.2
Release:        %autorelease
Summary:        Kubernetes API server libraries for custom resources
License:        Apache-2.0
URL:            https://github.com/kubernetes/apiextensions-apiserver
#!RemoteAsset:  sha256:a70670059ef2317f351b5f4d55e010af909382c5d8f7b765e935242e85ab6eb5
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# https://github.com/google/cel-go/releases/tag/v0.30.0
Patch0:         1000-adjust-cel-go-0.30-cost-tests.patch
# https://github.com/kubernetes/kubernetes/issues/129979
Patch1:         1001-order-conversion-test-teardown.patch

BuildOption(check):  -short

BuildRequires:  etcd
BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/emicklei/go-restful/v3)
BuildRequires:  go(github.com/fxamacker/cbor/v2)
BuildRequires:  go(github.com/google/cel-go) >= 0.30.0
BuildRequires:  go(github.com/google/gnostic-models)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.etcd.io/etcd/client/pkg/v3)
BuildRequires:  go(go.etcd.io/etcd/client/v3)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(go.yaml.in/yaml/v2)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(gopkg.in/evanphx/json-patch.v4)
BuildRequires:  go(k8s.io/api)
BuildRequires:  go(k8s.io/apimachinery)
BuildRequires:  go(k8s.io/apiserver)
BuildRequires:  go(k8s.io/client-go)
BuildRequires:  go(k8s.io/component-base)
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/kube-openapi)
BuildRequires:  go(k8s.io/utils)
BuildRequires:  go(sigs.k8s.io/json)
BuildRequires:  go(sigs.k8s.io/randfill)
BuildRequires:  go(sigs.k8s.io/structured-merge-diff/v6)
BuildRequires:  go(sigs.k8s.io/yaml)

Provides:       go(k8s.io/apiextensions-apiserver) = %{version}

Requires:       go(github.com/emicklei/go-restful/v3)
Requires:       go(github.com/google/cel-go)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)
Requires:       go(github.com/stretchr/testify)
Requires:       go(go.etcd.io/etcd/client/pkg/v3)
Requires:       go(go.etcd.io/etcd/client/v3)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/text)
Requires:       go(google.golang.org/grpc)
Requires:       go(k8s.io/api)
Requires:       go(k8s.io/apimachinery)
Requires:       go(k8s.io/apiserver)
Requires:       go(k8s.io/client-go)
Requires:       go(k8s.io/component-base)
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/kube-openapi)
Requires:       go(k8s.io/utils)
Requires:       go(sigs.k8s.io/json)
Requires:       go(sigs.k8s.io/randfill)
Requires:       go(sigs.k8s.io/structured-merge-diff/v6)

%description
The API extensions library provides custom resource types,
schema validation, and server support for Kubernetes custom resources.

# Integration fixtures start the system etcd executable.
%check -p
# The package is noarch, but the etcd fixture runs on the build host.
if [ "$(uname -m)" = riscv64 ]; then
    export ETCD_UNSUPPORTED_ARCH=riscv64
fi

# The standalone integration suite expects an etcd endpoint. Use a temporary
# loopback server with OS-assigned ports to keep concurrent builds isolated.
etcd_test_dir=$(mktemp -d)
etcd --data-dir "$etcd_test_dir/data" \
    --listen-client-urls http://127.0.0.1:0 \
    --advertise-client-urls http://127.0.0.1:0 \
    --listen-peer-urls http://127.0.0.1:0 \
    --initial-advertise-peer-urls http://127.0.0.1:0 \
    --initial-cluster default=http://127.0.0.1:0 \
    > "$etcd_test_dir/etcd.log" 2>&1 &
etcd_test_pid=$!
trap 'kill "$etcd_test_pid" 2>/dev/null || :; wait "$etcd_test_pid" 2>/dev/null || :; rm -rf "$etcd_test_dir"' EXIT
for attempt in $(seq 1 45); do
    etcd_test_address=$(sed -n '/serving client traffic insecurely/s/.*"address":"\(127\.0\.0\.1:[1-9][0-9]*\)".*/\1/p' "$etcd_test_dir/etcd.log")
    if [ -n "$etcd_test_address" ]; then
        break
    fi
    if ! kill -0 "$etcd_test_pid" 2>/dev/null; then
        break
    fi
    sleep 1
done
if [ -z "$etcd_test_address" ]; then
    cat "$etcd_test_dir/etcd.log"
    exit 1
fi
export KUBE_INTEGRATION_ETCD_URL="http://$etcd_test_address"

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
