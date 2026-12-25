# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           etcd
%define go_import_path  go.etcd.io/etcd

Name:           go-etcd-io-etcd
Version:        3.7.2
Release:        %autorelease
Summary:        etcd v3 API and Go client modules
License:        Apache-2.0
URL:            https://github.com/etcd-io/etcd
#!RemoteAsset:  sha256:5f5bfff6886c47ac841f46097b30f9aae917e918adf158d0b81042d078af93d0
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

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
BuildRequires:  go(gotest.tools/v3)
BuildRequires:  go(k8s.io/utils)
BuildRequires:  go(sigs.k8s.io/yaml)

Provides:       go(go.etcd.io/etcd/api/v3) = %{version}
Provides:       go(go.etcd.io/etcd/client/pkg/v3) = %{version}
Provides:       go(go.etcd.io/etcd/client/v3) = %{version}
Requires:       go(github.com/coreos/go-semver)
Requires:       go(github.com/coreos/go-systemd/v22)
Requires:       go(github.com/dustin/go-humanize)
Requires:       go(github.com/golang/protobuf)
Requires:       go(github.com/grpc-ecosystem/go-grpc-middleware/providers/prometheus)
Requires:       go(github.com/grpc-ecosystem/grpc-gateway/v2)
Requires:       go(github.com/prometheus/client_golang)
Requires:       go(go.uber.org/zap)
Requires:       go(golang.org/x/sys)
Requires:       go(google.golang.org/genproto/googleapis/api)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)
Requires:       go(sigs.k8s.io/yaml)

%description
This package contains the etcd v3 protobuf and gRPC API, shared client
helpers, and Go client.

%package server
Summary:        Go libraries for embedding the etcd server
Requires:       %{name} = %{version}-%{release}
Provides:       go(go.etcd.io/etcd/pkg/v3) = %{version}
Provides:       go(go.etcd.io/etcd/server/v3) = %{version}
Requires:       go(github.com/golang-jwt/jwt/v5)
Requires:       go(github.com/grpc-ecosystem/go-grpc-middleware/v2)
Requires:       go(github.com/jonboulle/clockwork)
Requires:       go(github.com/prometheus/client_model)
Requires:       go(github.com/soheilhy/cmux)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)
Requires:       go(github.com/tmc/grpc-websocket-proxy)
Requires:       go(github.com/xiang90/probing)
Requires:       go(go.etcd.io/bbolt)
Requires:       go(go.etcd.io/raft/v3)
Requires:       go(go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc)
Requires:       go(go.opentelemetry.io/otel/sdk)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/time)
Requires:       go(gopkg.in/natefinch/lumberjack.v2)
Requires:       go(k8s.io/utils)

%description server
The etcd server and shared server packages support programs that embed
an etcd instance, such as Kubernetes API server test suites.

%prep -a
# Materialize client examples whose symlink targets are integration tests.
cp -aL client/v3 client-v3-src
rm -rf client/v3
mv client-v3-src client/v3

# Stage the API, client, and server modules at their canonical Go paths.
install -d modules/client
for module in api client/pkg pkg server; do
    install -d "modules/$module"
    cp -a "$module" "modules/$module/v3"
done
cp -a client/v3 modules/client/
install -d modules/tests
cp -a tests/fixtures modules/tests/

%install
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}
cp -a modules/. %{buildroot}%{go_sys_gopath}/%{go_import_path}/
%go_generate_provides -i %{go_import_path} -v %{version}

%check
%go_common
export GOTOOLCHAIN=local
# Keep the upstream on-disk paths used by relative TLS fixture references.
source_dir="$(pwd)"
go_dir=%{_builddir}/go/src/%{go_import_path}
install -d "$go_dir/client/pkg" "$go_dir/api" "$go_dir/pkg" "$go_dir/server"
for module in api client/pkg pkg server; do
    ln -s "$source_dir/$module" "$go_dir/$module/v3"
done
ln -s "$source_dir/client/v3" "$go_dir/client/v3"
cd "$go_dir"
for module in api/v3 client/pkg/v3 client/v3 pkg/v3; do
    (cd "$module" && %{__go} test -short -timeout 3m ./...)
done
(cd server/v3 && %{__go} test -short -timeout 3m ./auth/... ./etcdserver/api/v3rpc/...)

%files
%doc README*
%license LICENSE
%{go_sys_gopath}/%{go_import_path}/api/v3
%{go_sys_gopath}/%{go_import_path}/client/pkg/v3
%{go_sys_gopath}/%{go_import_path}/client/v3
%{go_sys_gopath}/%{go_import_path}/tests/fixtures

%files server
%license LICENSE
%{go_sys_gopath}/%{go_import_path}/pkg/v3
%{go_sys_gopath}/%{go_import_path}/server/v3

%changelog
%autochangelog
