# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           etcd
%define go_import_path  go.etcd.io/etcd

%global go_submodules %{expand:
go.etcd.io/etcd/api/v3 %{version}
go.etcd.io/etcd/cache/v3 %{version}
go.etcd.io/etcd/client/pkg/v3 %{version}
go.etcd.io/etcd/client/v3 %{version}
go.etcd.io/etcd/pkg/v3 %{version}
go.etcd.io/etcd/server/v3 %{version}
}

Name:           go-etcd-io-etcd
Version:        3.7.2
Release:        %autorelease
Summary:        etcd v3 API, client and server libraries
License:        Apache-2.0
URL:            https://github.com/etcd-io/etcd
#!RemoteAsset:  sha256:5f5bfff6886c47ac841f46097b30f9aae917e918adf158d0b81042d078af93d0
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Embed: accept the Go 1.27 JSON field error path.
Patch2000:      2000-normalize-json-field-error-path.patch
# Preserve the full compaction workload on slower RISC-V builders.
Patch2001:      2001-allow-slow-concurrent-compaction-tests.patch

BuildRequires:  go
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
BuildRequires:  go(k8s.io/utils)
BuildRequires:  go(sigs.k8s.io/yaml)

Provides:       go(go.etcd.io/etcd/api/v3) = %{version}
Provides:       go(go.etcd.io/etcd/cache/v3) = %{version}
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
Requires:       go(github.com/stretchr/testify)
Requires:       go(github.com/tmc/grpc-websocket-proxy)
Requires:       go(github.com/xiang90/probing)
Requires:       go(go.etcd.io/bbolt)
Requires:       go(go.etcd.io/raft/v3)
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
This package contains the etcd v3 API, clients, shared helpers and embedded
server libraries. The modules are released together and installed at their
canonical import paths. The etcd command-line programs are packaged separately.

%prep -a
# Preserve the upstream directory layout for relative certificate fixtures.
for mapping in api:api/v3 cache:cache/v3 client/pkg:client/pkg/v3 \
               client/v3:client/v3 pkg:pkg/v3 server:server/v3; do
    source_dir=${mapping%%:*}
    import_dir=${mapping#*:}
    mkdir -p "%{_builddir}/go/src/%{go_import_path}/$(dirname "$import_dir")"
    ln -s "$(pwd)/$source_dir" "%{_builddir}/go/src/%{go_import_path}/$import_dir"
done

%install
for mapping in api:api/v3 cache:cache/v3 client/pkg:client/pkg/v3 \
               client/v3:client/v3 pkg:pkg/v3 server:server/v3; do
    source_dir=${mapping%%:*}
    import_dir=${mapping#*:}
    install -d "%{buildroot}%{go_sys_gopath}/%{go_import_path}/$import_dir"
    cp -aL "$source_dir/." "%{buildroot}%{go_sys_gopath}/%{go_import_path}/$import_dir/"
done
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}/tests
cp -a tests/fixtures %{buildroot}%{go_sys_gopath}/%{go_import_path}/tests/
# Relocated modules still need their shared certificate fixtures downstream.
ln -s ../tests %{buildroot}%{go_sys_gopath}/%{go_import_path}/server/tests
ln -s ../tests %{buildroot}%{go_sys_gopath}/%{go_import_path}/pkg/tests
%go_generate_provides

%check
%go_common
export GOTOOLCHAIN=local GOPROXY=off
for module in api/v3 cache/v3 client/pkg/v3 client/v3 pkg/v3 server/v3; do
    (
        cd %{_builddir}/go/src/%{go_import_path}/$module
        # Go 1.27 vet rejects the deprecated v2store pointer-to-value error.
        go test -v -short -vet=off ./...
    )
done

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
