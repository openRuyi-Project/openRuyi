# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           apiserver
%define go_import_path  k8s.io/apiserver
# fieldmanager bench_test.go reads ../../../../../../../../api/openapi-spec/swagger.json
# from the Kubernetes monorepo root, which is absent in this standalone sub-repo tarball.
%define go_test_exclude %{go_import_path}/pkg/endpoints/handlers/fieldmanager

Name:           go-k8s-apiserver
Version:        0.36.2
Release:        %autorelease
Summary:        Library for building a Kubernetes API server
License:        Apache-2.0
URL:            https://github.com/kubernetes/apiserver
#!RemoteAsset:  sha256:8a6cba51a468271854ddda86895f121a050795c3c0c1fe3087d073c05d58e061
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Legacy %q format args trigger vet errors; go-oidc/v3 3.17.0 changed unsupported-alg wording and cached JWKS cancellation.
BuildOption(check):  -vet=off -skip '^TestToken$/^invalid-signing-alg$|^TestJWKSMetrics$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/blang/semver/v4)
BuildRequires:  go(github.com/coreos/go-oidc/v3)
BuildRequires:  go(github.com/coreos/go-systemd/v22)
BuildRequires:  go(github.com/emicklei/go-restful/v3)
BuildRequires:  go(github.com/fsnotify/fsnotify)
BuildRequires:  go(github.com/go-logr/logr)
BuildRequires:  go(github.com/go-openapi/jsonreference)
BuildRequires:  go(github.com/google/cel-go)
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
BuildRequires:  go(go.opentelemetry.io/auto/sdk)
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
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(google.golang.org/genproto/googleapis/api)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(gopkg.in/evanphx/json-patch.v4)
BuildRequires:  go(gopkg.in/go-jose/go-jose.v2)
BuildRequires:  go(gopkg.in/natefinch/lumberjack.v2)
BuildRequires:  go(k8s.io/api)
BuildRequires:  go(k8s.io/apimachinery)
BuildRequires:  go(k8s.io/client-go)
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

Provides:       go(k8s.io/apiserver) = %{version}

Requires:       go(github.com/blang/semver/v4)
Requires:       go(github.com/coreos/go-oidc/v3)
Requires:       go(github.com/coreos/go-systemd/v22)
Requires:       go(github.com/emicklei/go-restful/v3)
Requires:       go(github.com/fsnotify/fsnotify)
Requires:       go(github.com/go-logr/logr)
Requires:       go(github.com/google/cel-go)
Requires:       go(github.com/google/gnostic-models)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/gorilla/websocket)
Requires:       go(github.com/grpc-ecosystem/go-grpc-middleware/providers/prometheus)
Requires:       go(github.com/munnerz/goautoneg)
Requires:       go(github.com/mxk/go-flowrate)
Requires:       go(github.com/spf13/pflag)
Requires:       go(go.etcd.io/etcd/api/v3)
Requires:       go(go.etcd.io/etcd/client/pkg/v3)
Requires:       go(go.etcd.io/etcd/client/v3)
Requires:       go(go.etcd.io/etcd/server/v3)
Requires:       go(go.opentelemetry.io/auto/sdk)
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
Requires:       go(golang.org/x/time)
Requires:       go(google.golang.org/genproto/googleapis/api)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)
Requires:       go(gopkg.in/evanphx/json-patch.v4)
Requires:       go(gopkg.in/natefinch/lumberjack.v2)
Requires:       go(k8s.io/api)
Requires:       go(k8s.io/apimachinery)
Requires:       go(k8s.io/client-go)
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
apiserver provides the reusable server, admission, authorization, storage, and
OpenAPI machinery for building Kubernetes-style aggregated API servers.

%prep -a
# Adapt go-oidc v2 import to the distro's go-oidc/v3 package path.
sed -i 's|"github.com/coreos/go-oidc"|"github.com/coreos/go-oidc/v3/oidc"|' \
    plugin/pkg/authenticator/token/oidc/oidc.go
# Satisfy etcd v3.7 clientv3.KV interface (added GetStream) on factory_test mockKV.
cat <<'EOF' >> pkg/storage/storagebackend/factory/factory_test.go
func (mockKV) GetStream(ctx context.Context, key string, opts ...clientv3.OpOption) (clientv3.GetStreamChan, error) {
	return nil, nil
}
EOF

%files
%doc CONTRIBUTING.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
