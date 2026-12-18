# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: wangyf0611 <wangyufeng@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           containerd
%define go_import_path  github.com/containerd/containerd/v2
%global commit          b7a25261e029d68978bbf290df0a62fc819b3c51

Name:           containerd
Version:        2.4.2
Release:        %autorelease
Summary:        Industry-standard container runtime
License:        Apache-2.0
URL:            https://containerd.io
VCS:            git:https://github.com/containerd/containerd.git
#!RemoteAsset:  sha256:02cbbecd0ef78a521d124afa791b843ba5458ef206e1f7f017999ff45c80c0b4
Source0:        https://github.com/containerd/containerd/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires:  go >= 1.26.6
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  make
BuildRequires:  systemd-rpm-macros
# Optional integration-only modules not packaged in openRuyi are omitted
# from the dependency list; the complete module source tree is still shipped.
BuildRequires:  go(dario.cat/mergo)
BuildRequires:  go(github.com/Microsoft/hcsshim)
BuildRequires:  go(github.com/Microsoft/hcsshim/cmd/containerd-shim-runhcs-v1/stats)
BuildRequires:  go(github.com/checkpoint-restore/go-criu/v7)
BuildRequires:  go(github.com/checkpoint-restore/go-criu/v7/stats)
BuildRequires:  go(github.com/checkpoint-restore/go-criu/v7/utils)
BuildRequires:  go(github.com/containerd/btrfs/v2)
BuildRequires:  go(github.com/containerd/cgroups/v3)
BuildRequires:  go(github.com/containerd/console)
BuildRequires:  go(github.com/containerd/continuity)
BuildRequires:  go(github.com/containerd/continuity/fs)
BuildRequires:  go(github.com/containerd/continuity/fs/fstest)
BuildRequires:  go(github.com/containerd/continuity/sysx)
BuildRequires:  go(github.com/containerd/errdefs)
BuildRequires:  go(github.com/containerd/errdefs/pkg/errgrpc)
BuildRequires:  go(github.com/containerd/fifo)
BuildRequires:  go(github.com/containerd/go-cni)
BuildRequires:  go(github.com/containerd/go-dmverity/pkg/utils)
BuildRequires:  go(github.com/containerd/go-dmverity/pkg/verity)
BuildRequires:  go(github.com/containerd/go-runc)
BuildRequires:  go(github.com/containerd/log)
BuildRequires:  go(github.com/containerd/log/logtest)
BuildRequires:  go(github.com/containerd/log/otel)
BuildRequires:  go(github.com/containerd/nri)
BuildRequires:  go(github.com/containerd/nri/pkg/adaptation)
BuildRequires:  go(github.com/containerd/nri/pkg/api)
BuildRequires:  go(github.com/containerd/nri/pkg/runtime-tools/generate)
BuildRequires:  go(github.com/containerd/nri/plugins/default-validator)
BuildRequires:  go(github.com/containerd/nri/types/v1)
BuildRequires:  go(github.com/containerd/otelttrpc)
BuildRequires:  go(github.com/containerd/platforms)
BuildRequires:  go(github.com/containerd/plugin)
BuildRequires:  go(github.com/containerd/plugin/registry)
BuildRequires:  go(github.com/containerd/ttrpc)
BuildRequires:  go(github.com/containerd/typeurl/v2)
BuildRequires:  go(github.com/containernetworking/plugins/pkg/ns)
BuildRequires:  go(github.com/coreos/go-systemd/v22/daemon)
BuildRequires:  go(github.com/distribution/reference)
BuildRequires:  go(github.com/docker/go-events)
BuildRequires:  go(github.com/docker/go-metrics)
BuildRequires:  go(github.com/docker/go-units)
BuildRequires:  go(github.com/erofs/go-erofs)
BuildRequires:  go(github.com/fsnotify/fsnotify)
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/grpc-ecosystem/go-grpc-middleware/providers/prometheus)
BuildRequires:  go(github.com/intel/goresctrl/pkg/blockio)
BuildRequires:  go(github.com/intel/goresctrl/pkg/rdt)
BuildRequires:  go(github.com/klauspost/compress/gzip)
BuildRequires:  go(github.com/klauspost/compress/zstd)
BuildRequires:  go(github.com/mdlayher/vsock)
BuildRequires:  go(github.com/moby/locker)
BuildRequires:  go(github.com/moby/sys/mountinfo)
BuildRequires:  go(github.com/moby/sys/signal)
BuildRequires:  go(github.com/moby/sys/symlink)
BuildRequires:  go(github.com/moby/sys/user)
BuildRequires:  go(github.com/moby/sys/userns)
BuildRequires:  go(github.com/opencontainers/go-digest)
BuildRequires:  go(github.com/opencontainers/go-digest/digestset)
BuildRequires:  go(github.com/opencontainers/image-spec/identity)
BuildRequires:  go(github.com/opencontainers/image-spec/specs-go)
BuildRequires:  go(github.com/opencontainers/image-spec/specs-go/v1)
BuildRequires:  go(github.com/opencontainers/runtime-spec/specs-go)
BuildRequires:  go(github.com/opencontainers/runtime-spec/specs-go/features)
BuildRequires:  go(github.com/opencontainers/selinux/go-selinux)
BuildRequires:  go(github.com/opencontainers/selinux/go-selinux/label)
BuildRequires:  go(github.com/pelletier/go-toml/v2)
BuildRequires:  go(github.com/pelletier/go-toml/v2/unstable)
BuildRequires:  go(github.com/prometheus/client_golang/prometheus)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/tchap/go-patricia/v2/patricia)
BuildRequires:  go(github.com/urfave/cli/v3)
BuildRequires:  go(github.com/vishvananda/netlink)
BuildRequires:  go(go.etcd.io/bbolt)
BuildRequires:  go(go.etcd.io/bbolt/errors)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/attribute)
BuildRequires:  go(go.opentelemetry.io/otel/codes)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlptrace)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp)
BuildRequires:  go(go.opentelemetry.io/otel/propagation)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/trace)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/trace/tracetest)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(golang.org/x/sync/errgroup)
BuildRequires:  go(golang.org/x/sync/semaphore)
BuildRequires:  go(golang.org/x/sys/unix)
BuildRequires:  go(golang.org/x/time/rate)
BuildRequires:  go(google.golang.org/genproto/googleapis/rpc)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/grpc/backoff)
BuildRequires:  go(google.golang.org/grpc/codes)
BuildRequires:  go(google.golang.org/grpc/connectivity)
BuildRequires:  go(google.golang.org/grpc/credentials)
BuildRequires:  go(google.golang.org/grpc/credentials/insecure)
BuildRequires:  go(google.golang.org/grpc/grpclog)
BuildRequires:  go(google.golang.org/grpc/health)
BuildRequires:  go(google.golang.org/grpc/health/grpc_health_v1)
BuildRequires:  go(google.golang.org/grpc/metadata)
BuildRequires:  go(google.golang.org/grpc/resolver)
BuildRequires:  go(google.golang.org/grpc/stats)
BuildRequires:  go(google.golang.org/grpc/status)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect/protoreflect)
BuildRequires:  go(google.golang.org/protobuf/runtime/protoimpl)
BuildRequires:  go(google.golang.org/protobuf/types/descriptorpb)
BuildRequires:  go(google.golang.org/protobuf/types/known/anypb)
BuildRequires:  go(google.golang.org/protobuf/types/known/emptypb)
BuildRequires:  go(google.golang.org/protobuf/types/known/fieldmaskpb)
BuildRequires:  go(google.golang.org/protobuf/types/known/timestamppb)
BuildRequires:  go(k8s.io/apimachinery/pkg/api/resource)
BuildRequires:  go(k8s.io/apimachinery/pkg/util/net)
BuildRequires:  go(k8s.io/apimachinery/pkg/util/sets)
BuildRequires:  go(k8s.io/client-go/util/cert)
BuildRequires:  go(k8s.io/cri-api/pkg/apis)
BuildRequires:  go(k8s.io/cri-api/pkg/apis/runtime/v1)
BuildRequires:  go(k8s.io/cri-api/pkg/errors)
BuildRequires:  go(k8s.io/cri-streaming/pkg/streaming)
BuildRequires:  go(k8s.io/cri-streaming/pkg/streaming/remotecommand)
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/streaming/pkg/runtime)
BuildRequires:  go(tags.cncf.io/container-device-interface/pkg/cdi)
BuildRequires:  go(tags.cncf.io/container-device-interface/pkg/parser)

Requires:       runc
%{?systemd_requires}

%description
containerd is an industry-standard container runtime with an emphasis on
simplicity, robustness, and portability. It manages the complete container
lifecycle of its host system, including image transfer and storage, container
execution and supervision, low-level storage, and network attachments.
The CRI plugin is included for Kubernetes integration.

%package -n go-github-containerd-containerd
Summary:        Containerd Go libraries
BuildArch:      noarch

Provides:       go(github.com/containerd/containerd/v2) = %{version}
Provides:       go(github.com/containerd/containerd/api) = 1.12.0

Requires:       go(dario.cat/mergo)
Requires:       go(github.com/Microsoft/hcsshim)
Requires:       go(github.com/Microsoft/hcsshim/cmd/containerd-shim-runhcs-v1/stats)
Requires:       go(github.com/checkpoint-restore/go-criu/v7)
Requires:       go(github.com/checkpoint-restore/go-criu/v7/stats)
Requires:       go(github.com/checkpoint-restore/go-criu/v7/utils)
Requires:       go(github.com/containerd/btrfs/v2)
Requires:       go(github.com/containerd/cgroups/v3)
Requires:       go(github.com/containerd/console)
Requires:       go(github.com/containerd/continuity)
Requires:       go(github.com/containerd/continuity/fs)
Requires:       go(github.com/containerd/continuity/fs/fstest)
Requires:       go(github.com/containerd/continuity/sysx)
Requires:       go(github.com/containerd/errdefs)
Requires:       go(github.com/containerd/errdefs/pkg/errgrpc)
Requires:       go(github.com/containerd/fifo)
Requires:       go(github.com/containerd/go-cni)
Requires:       go(github.com/containerd/go-dmverity/pkg/utils)
Requires:       go(github.com/containerd/go-dmverity/pkg/verity)
Requires:       go(github.com/containerd/go-runc)
Requires:       go(github.com/containerd/log)
Requires:       go(github.com/containerd/log/logtest)
Requires:       go(github.com/containerd/log/otel)
Requires:       go(github.com/containerd/nri)
Requires:       go(github.com/containerd/nri/pkg/adaptation)
Requires:       go(github.com/containerd/nri/pkg/api)
Requires:       go(github.com/containerd/nri/pkg/runtime-tools/generate)
Requires:       go(github.com/containerd/nri/plugins/default-validator)
Requires:       go(github.com/containerd/nri/types/v1)
Requires:       go(github.com/containerd/otelttrpc)
Requires:       go(github.com/containerd/platforms)
Requires:       go(github.com/containerd/plugin)
Requires:       go(github.com/containerd/plugin/registry)
Requires:       go(github.com/containerd/ttrpc)
Requires:       go(github.com/containerd/typeurl/v2)
Requires:       go(github.com/containernetworking/plugins/pkg/ns)
Requires:       go(github.com/coreos/go-systemd/v22/daemon)
Requires:       go(github.com/distribution/reference)
Requires:       go(github.com/docker/go-events)
Requires:       go(github.com/docker/go-metrics)
Requires:       go(github.com/docker/go-units)
Requires:       go(github.com/erofs/go-erofs)
Requires:       go(github.com/fsnotify/fsnotify)
Requires:       go(github.com/google/go-cmp/cmp)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/grpc-ecosystem/go-grpc-middleware/providers/prometheus)
Requires:       go(github.com/intel/goresctrl/pkg/blockio)
Requires:       go(github.com/intel/goresctrl/pkg/rdt)
Requires:       go(github.com/klauspost/compress/gzip)
Requires:       go(github.com/klauspost/compress/zstd)
Requires:       go(github.com/mdlayher/vsock)
Requires:       go(github.com/moby/locker)
Requires:       go(github.com/moby/sys/mountinfo)
Requires:       go(github.com/moby/sys/signal)
Requires:       go(github.com/moby/sys/symlink)
Requires:       go(github.com/moby/sys/user)
Requires:       go(github.com/moby/sys/userns)
Requires:       go(github.com/opencontainers/go-digest)
Requires:       go(github.com/opencontainers/go-digest/digestset)
Requires:       go(github.com/opencontainers/image-spec/identity)
Requires:       go(github.com/opencontainers/image-spec/specs-go)
Requires:       go(github.com/opencontainers/image-spec/specs-go/v1)
Requires:       go(github.com/opencontainers/runtime-spec/specs-go)
Requires:       go(github.com/opencontainers/runtime-spec/specs-go/features)
Requires:       go(github.com/opencontainers/selinux/go-selinux)
Requires:       go(github.com/opencontainers/selinux/go-selinux/label)
Requires:       go(github.com/pelletier/go-toml/v2)
Requires:       go(github.com/pelletier/go-toml/v2/unstable)
Requires:       go(github.com/prometheus/client_golang/prometheus)
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(github.com/stretchr/testify/assert)
Requires:       go(github.com/tchap/go-patricia/v2/patricia)
Requires:       go(github.com/urfave/cli/v3)
Requires:       go(github.com/vishvananda/netlink)
Requires:       go(go.etcd.io/bbolt)
Requires:       go(go.etcd.io/bbolt/errors)
Requires:       go(go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc)
Requires:       go(go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/attribute)
Requires:       go(go.opentelemetry.io/otel/codes)
Requires:       go(go.opentelemetry.io/otel/exporters/otlp/otlptrace)
Requires:       go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc)
Requires:       go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp)
Requires:       go(go.opentelemetry.io/otel/propagation)
Requires:       go(go.opentelemetry.io/otel/sdk/trace)
Requires:       go(go.opentelemetry.io/otel/sdk/trace/tracetest)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(golang.org/x/sync/errgroup)
Requires:       go(golang.org/x/sync/semaphore)
Requires:       go(golang.org/x/sys/unix)
Requires:       go(golang.org/x/time/rate)
Requires:       go(google.golang.org/genproto/googleapis/rpc)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/grpc/backoff)
Requires:       go(google.golang.org/grpc/codes)
Requires:       go(google.golang.org/grpc/connectivity)
Requires:       go(google.golang.org/grpc/credentials)
Requires:       go(google.golang.org/grpc/credentials/insecure)
Requires:       go(google.golang.org/grpc/grpclog)
Requires:       go(google.golang.org/grpc/health)
Requires:       go(google.golang.org/grpc/health/grpc_health_v1)
Requires:       go(google.golang.org/grpc/metadata)
Requires:       go(google.golang.org/grpc/resolver)
Requires:       go(google.golang.org/grpc/stats)
Requires:       go(google.golang.org/grpc/status)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/reflect/protoreflect)
Requires:       go(google.golang.org/protobuf/runtime/protoimpl)
Requires:       go(google.golang.org/protobuf/types/descriptorpb)
Requires:       go(google.golang.org/protobuf/types/known/anypb)
Requires:       go(google.golang.org/protobuf/types/known/emptypb)
Requires:       go(google.golang.org/protobuf/types/known/fieldmaskpb)
Requires:       go(google.golang.org/protobuf/types/known/timestamppb)
Requires:       go(k8s.io/apimachinery/pkg/api/resource)
Requires:       go(k8s.io/apimachinery/pkg/util/net)
Requires:       go(k8s.io/apimachinery/pkg/util/sets)
Requires:       go(k8s.io/client-go/util/cert)
Requires:       go(k8s.io/cri-api/pkg/apis)
Requires:       go(k8s.io/cri-api/pkg/apis/runtime/v1)
Requires:       go(k8s.io/cri-api/pkg/errors)
Requires:       go(k8s.io/cri-streaming/pkg/streaming)
Requires:       go(k8s.io/cri-streaming/pkg/streaming/remotecommand)
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/streaming/pkg/runtime)
Requires:       go(tags.cncf.io/container-device-interface/pkg/cdi)
Requires:       go(tags.cncf.io/container-device-interface/pkg/parser)

%description -n go-github-containerd-containerd
Go libraries and API definitions from the containerd repository snapshot.

%prep
%autosetup -n %{name}-%{version}

%build
# Keep a clean upstream source snapshot for the library subpackage.
rm -rf %{_builddir}/library-source
mkdir -p %{_builddir}/library-source
cp -a ./. %{_builddir}/library-source/
export GO111MODULE=on
export GOFLAGS="-mod=vendor -trimpath -modcacherw"
export GOCACHE=%{_builddir}/go-build-cache
export CGO_ENABLED=0
%make_build VERSION=v%{version} REVISION=%{commit} \
    STATIC=1 GO_BUILD_FLAGS="-trimpath" \
    COMMANDS="ctr containerd containerd-shim-runc-v2" binaries

%install
install -Dpm0755 bin/containerd %{buildroot}%{_bindir}/containerd
install -Dpm0755 bin/containerd-shim-runc-v2 \
    %{buildroot}%{_bindir}/containerd-shim-runc-v2
install -Dpm0755 bin/ctr %{buildroot}%{_bindir}/ctr

install -Dpm0644 containerd.service %{buildroot}%{_unitdir}/containerd.service
sed -i 's#/usr/local/bin/containerd#%{_bindir}/containerd#' \
    %{buildroot}%{_unitdir}/containerd.service

install -d %{buildroot}%{_sysconfdir}/containerd
bin/containerd config default > %{buildroot}%{_sysconfdir}/containerd/config.toml

# Source tree for the go-github-containerd-containerd library subpackage.
install -d %{buildroot}%{go_sys_gopath}/github.com/containerd/containerd/v2
install -d %{buildroot}%{go_sys_gopath}/github.com/containerd/containerd/api
cp -a %{_builddir}/library-source/. %{buildroot}%{go_sys_gopath}/github.com/containerd/containerd/v2/
rm -rf %{buildroot}%{go_sys_gopath}/github.com/containerd/containerd/v2/api
rm -rf %{buildroot}%{go_sys_gopath}/github.com/containerd/containerd/v2/vendor
cp -a %{_builddir}/library-source/api/. %{buildroot}%{go_sys_gopath}/github.com/containerd/containerd/api/
rm -rf %{buildroot}%{go_sys_gopath}/github.com/containerd/containerd/api/vendor

%check
export GOTOOLCHAIN=local
export GOCACHE=%{_builddir}/go-build-cache
CGO_ENABLED=0 go test -mod=vendor ./core/images/...
%{buildroot}%{_bindir}/containerd --version
%{buildroot}%{_bindir}/ctr --version
%{buildroot}%{_bindir}/containerd-shim-runc-v2 --help >/dev/null
grep -q 'io.containerd.grpc.v1.cri' \
    %{buildroot}%{_sysconfdir}/containerd/config.toml

%post
%systemd_post containerd.service

%preun
%systemd_preun containerd.service

%postun
%systemd_postun_with_restart containerd.service

%files
%doc README.md RELEASES.md docs/
%license LICENSE NOTICE vendor/modules.txt
%{_bindir}/containerd
%{_bindir}/containerd-shim-runc-v2
%{_bindir}/ctr
%dir %{_sysconfdir}/containerd
%config(noreplace) %{_sysconfdir}/containerd/config.toml
%{_unitdir}/containerd.service

%files -n go-github-containerd-containerd
%doc README.md RELEASES.md
%license LICENSE NOTICE
%{go_sys_gopath}/github.com/containerd/containerd/v2
%{go_sys_gopath}/github.com/containerd/containerd/api

%changelog
%autochangelog
