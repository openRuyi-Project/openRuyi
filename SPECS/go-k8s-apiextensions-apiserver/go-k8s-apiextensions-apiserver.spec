# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           apiextensions-apiserver
%define go_import_path  k8s.io/apiextensions-apiserver

Name:           go-k8s-apiextensions-apiserver
Version:        0.37.0
Release:        %autorelease
Summary:        Kubernetes API extension server libraries
License:        Apache-2.0
URL:            https://github.com/kubernetes/apiextensions-apiserver
#!RemoteAsset:  sha256:4fcd96dda54b8023b3c98f9b68d6d410996cfa8e26c219535f89a73437ad9586
Source0:        https://github.com/kubernetes/apiextensions-apiserver/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Account for the intentional CEL 0.30 short-circuit cost reduction.
Patch1000:      1000-update-cel-0.30-runtime-cost-expectations.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  etcd
BuildRequires:  python3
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
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(gopkg.in/evanphx/json-patch.v4)
BuildRequires:  go(k8s.io/api) >= 0.37.0
BuildRequires:  go(k8s.io/apimachinery) >= 0.37.0
BuildRequires:  go(k8s.io/apiserver)
BuildRequires:  go(k8s.io/client-go) >= 0.37.0
BuildRequires:  go(k8s.io/component-base)
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/kube-openapi)
BuildRequires:  go(k8s.io/utils)
BuildRequires:  go(sigs.k8s.io/json)
BuildRequires:  go(sigs.k8s.io/randfill)
BuildRequires:  go(sigs.k8s.io/structured-merge-diff/v6)
BuildRequires:  go(sigs.k8s.io/yaml)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/emicklei/go-restful/v3)
Requires:       go(github.com/google/cel-go) >= 0.30.0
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
Requires:       go(k8s.io/api) >= 0.37.0
Requires:       go(k8s.io/apimachinery) >= 0.37.0
Requires:       go(k8s.io/apiserver)
Requires:       go(k8s.io/client-go) >= 0.37.0
Requires:       go(k8s.io/component-base)
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/kube-openapi)
Requires:       go(k8s.io/utils)
Requires:       go(sigs.k8s.io/json)
Requires:       go(sigs.k8s.io/randfill)
Requires:       go(sigs.k8s.io/structured-merge-diff/v6)

%description
These libraries implement Kubernetes custom resource definitions and
the associated API extension server.

%check -p
# The integration suites start their own API servers and need a local etcd.
# Upstream etcd requires explicit opt-in on architectures outside its support tier.
# Query Go because this source RPM has BuildArch: noarch.
export ETCD_UNSUPPORTED_ARCH="$(go env GOARCH)"
stop_etcd() {
    kill "$etcd_pid"
    # etcd re-raises SIGTERM after its shutdown handlers complete.
    if wait "$etcd_pid"; then
        return 0
    else
        test "$?" -eq 143
    fi
}
etcd_dir=$(mktemp -d)
read -r etcd_client_port etcd_peer_port < <(python3 -c \
    'import socket; s=[socket.socket() for _ in range(2)]; [v.bind(("127.0.0.1",0)) for v in s]; print(*(v.getsockname()[1] for v in s))')
export KUBE_INTEGRATION_ETCD_URL="http://127.0.0.1:$etcd_client_port"
etcd --data-dir="$etcd_dir/data" \
    --listen-client-urls="$KUBE_INTEGRATION_ETCD_URL" \
    --advertise-client-urls="$KUBE_INTEGRATION_ETCD_URL" \
    --listen-peer-urls="http://127.0.0.1:$etcd_peer_port" \
    --initial-advertise-peer-urls="http://127.0.0.1:$etcd_peer_port" \
    --initial-cluster="default=http://127.0.0.1:$etcd_peer_port" \
    > "$etcd_dir/etcd.log" 2>&1 &
etcd_pid=$!
trap 'if kill -0 "$etcd_pid" 2>/dev/null; then stop_etcd; fi; cat "$etcd_dir/etcd.log"; rm -rf "$etcd_dir"' EXIT
for attempt in $(seq 1 30); do
    kill -0 "$etcd_pid"
    if etcdctl --endpoints="$KUBE_INTEGRATION_ETCD_URL" \
        --dial-timeout=2s --command-timeout=2s endpoint health; then
        break
    fi
    sleep 1
done
etcdctl --endpoints="$KUBE_INTEGRATION_ETCD_URL" endpoint health
export GODEBUG=asynctimerchan=0,httpmuxgo121=0

%check -a
stop_etcd
trap - EXIT
rm -rf "$etcd_dir"

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
