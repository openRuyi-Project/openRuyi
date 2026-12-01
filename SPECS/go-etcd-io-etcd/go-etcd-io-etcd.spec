# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           etcd
%define go_import_path  go.etcd.io/etcd
# server/v3 tests launch heavy multi-node clusters exceeding offline OBS limits;
# test short unit packages under api, client, pkg, and server auth/v3rpc.
%define go_test_exclude %{shrink:
    %{go_import_path}/server/v3/etcdserver
    %{go_import_path}/server/v3/lease
    %{go_import_path}/server/v3/mvcc
    %{go_import_path}/server/v3/proxy
    %{go_import_path}/server/v3/storage
    %{go_import_path}/tests
}

Name:           go-etcd-io-etcd
Version:        3.7.2
Release:        %autorelease
Summary:        etcd v3 API, client, pkg, and embedded server Go modules
License:        Apache-2.0
URL:            https://github.com/etcd-io/etcd
#!RemoteAsset:  sha256:5f5bfff6886c47ac841f46097b30f9aae917e918adf158d0b81042d078af93d0
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.27 vet rejects non-constant status.Errorf formats in retry_interceptor.go, and
# Go 1.27 encoding/json omits embedded field prefixes tested in TestLogRotation.
BuildOption(check):  -vet=off -short -skip '^TestLogRotation$/^invalid_logger_config$'

BuildRequires:  go >= 1.26
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/coreos/go-semver)
BuildRequires:  go(github.com/coreos/go-systemd/v22)
BuildRequires:  go(github.com/creack/pty)
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/golang-jwt/jwt/v5)
BuildRequires:  go(github.com/golang/protobuf)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/grpc-ecosystem/go-grpc-middleware/providers/prometheus)
BuildRequires:  go(github.com/grpc-ecosystem/go-grpc-middleware/v2)
BuildRequires:  go(github.com/grpc-ecosystem/grpc-gateway/v2)
BuildRequires:  go(github.com/jonboulle/clockwork)
BuildRequires:  go(github.com/prometheus/client_golang)
BuildRequires:  go(github.com/prometheus/client_model)
BuildRequires:  go(github.com/soheilhy/cmux)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/tmc/grpc-websocket-proxy)
BuildRequires:  go(github.com/xiang90/probing)
BuildRequires:  go(go.etcd.io/bbolt)
BuildRequires:  go(go.etcd.io/raft/v3)
BuildRequires:  go(go.opentelemetry.io/auto/sdk)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc)
BuildRequires:  go(go.opentelemetry.io/otel/sdk)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(go.uber.org/zap)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(google.golang.org/genproto/googleapis/api)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(gopkg.in/natefinch/lumberjack.v2)
BuildRequires:  go(k8s.io/utils)
BuildRequires:  go(sigs.k8s.io/yaml)

Provides:       go(go.etcd.io/etcd/api/v3) = %{version}
Provides:       go(go.etcd.io/etcd/client/pkg/v3) = %{version}
Provides:       go(go.etcd.io/etcd/client/v3) = %{version}
Provides:       go(go.etcd.io/etcd/pkg/v3) = %{version}
Provides:       go(go.etcd.io/etcd/server/v3) = %{version}

Requires:       go(github.com/coreos/go-semver)
Requires:       go(github.com/coreos/go-systemd/v22)
Requires:       go(github.com/creack/pty)
Requires:       go(github.com/dustin/go-humanize)
Requires:       go(github.com/golang-jwt/jwt/v5)
Requires:       go(github.com/golang/protobuf)
Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/grpc-ecosystem/go-grpc-middleware/providers/prometheus)
Requires:       go(github.com/grpc-ecosystem/go-grpc-middleware/v2)
Requires:       go(github.com/grpc-ecosystem/grpc-gateway/v2)
Requires:       go(github.com/jonboulle/clockwork)
Requires:       go(github.com/prometheus/client_golang)
Requires:       go(github.com/soheilhy/cmux)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)
Requires:       go(github.com/tmc/grpc-websocket-proxy)
Requires:       go(github.com/xiang90/probing)
Requires:       go(go.etcd.io/bbolt)
Requires:       go(go.etcd.io/raft/v3)
Requires:       go(go.opentelemetry.io/auto/sdk)
Requires:       go(go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc)
Requires:       go(go.opentelemetry.io/otel/sdk)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(go.uber.org/zap)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/time)
Requires:       go(google.golang.org/genproto/googleapis/api)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)
Requires:       go(gopkg.in/natefinch/lumberjack.v2)
Requires:       go(k8s.io/utils)
Requires:       go(sigs.k8s.io/yaml)

%description
This package provides the etcd v3 protobuf and gRPC API, shared client and
package helpers, Go client, and embeddable server library modules from the
same upstream repository.

%prep -a
cp -aL client/v3 client/v3-dereferenced
rm -rf client/v3
mv client/v3-dereferenced client/v3
# Retain api, client/pkg, client/v3, pkg, server, and shared test fixtures.
find . -maxdepth 1 -mindepth 1 -not -name api -not -name client \
    -not -name pkg -not -name server -not -name tests -not -name LICENSE \
    -not -name 'README*' -not -name '_build' -exec rm -rf {} +
find client -maxdepth 1 -mindepth 1 -not -name pkg -not -name v3 -exec rm -rf {} +
find tests -maxdepth 1 -mindepth 1 -not -name fixtures -exec rm -rf {} +
# Map api, client/pkg, pkg, and server to their /v3 module paths.
for dir in api client/pkg pkg server; do
    mv "$dir" "${dir}-src"
    mkdir -p "$dir"
    mv "${dir}-src" "$dir/v3"
done
# Keep relative ../../tests/fixtures paths resolving for pkg/v3 and server/v3 during %check.
ln -snf ../tests pkg/tests
ln -snf ../tests server/tests

%install -a
# Drop test-only fixture trees from the packaged GOPATH tree after copying for %check.
rm -rf %{buildroot}%{go_sys_gopath}/%{go_import_path}/tests \
       %{buildroot}%{go_sys_gopath}/%{go_import_path}/pkg/tests \
       %{buildroot}%{go_sys_gopath}/%{go_import_path}/server/tests

%files
%doc README*
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
