# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           containerd
%define go_import_path  github.com/containerd/containerd
# Break mutual bootstrap cycles with aufs, zfs, and imgcrypt (which import
# containerd v1 while cmd/containerd/builtins and pkg/cri import them), as
# well as live daemon/integration suites requiring root privileges.
%define go_test_exclude %{shrink:
    %{go_import_path}/cmd/containerd
    %{go_import_path}/cmd/containerd/builtins
    %{go_import_path}/integration
    %{go_import_path}/integration/remote
    %{go_import_path}/pkg/cri
}
%define go_test_exclude_glob %{shrink:
    %{go_import_path}/integration/*
    %{go_import_path}/pkg/cri/*
}

Name:           go-github-containerd-containerd
Version:        1.7.32
Release:        %autorelease
Summary:        Go client and library packages for containerd v1
License:        Apache-2.0
URL:            https://github.com/containerd/containerd
#!RemoteAsset:  sha256:8c962d99bf403bbd93824f7c323e791394d825069129c31912ae4c2c7d00b966
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(dario.cat/mergo)
BuildRequires:  go(github.com/AdaLogics/go-fuzz-headers)
BuildRequires:  go(github.com/AdamKorcz/go-118-fuzz-build)
BuildRequires:  go(github.com/Microsoft/go-winio)
BuildRequires:  go(github.com/Microsoft/hcsshim)
BuildRequires:  go(github.com/containerd/btrfs/v2)
BuildRequires:  go(github.com/containerd/cgroups/v3)
BuildRequires:  go(github.com/containerd/console)
BuildRequires:  go(github.com/containerd/containerd/api)
BuildRequires:  go(github.com/containerd/continuity)
BuildRequires:  go(github.com/containerd/errdefs)
BuildRequires:  go(github.com/containerd/fifo)
BuildRequires:  go(github.com/containerd/go-cni)
BuildRequires:  go(github.com/containerd/go-runc)
BuildRequires:  go(github.com/containerd/log)
BuildRequires:  go(github.com/containerd/nri)
BuildRequires:  go(github.com/containerd/platforms)
BuildRequires:  go(github.com/containerd/ttrpc)
BuildRequires:  go(github.com/containerd/typeurl/v2)
BuildRequires:  go(github.com/containernetworking/cni)
BuildRequires:  go(github.com/containernetworking/plugins)
BuildRequires:  go(github.com/coreos/go-systemd/v22)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/distribution/reference)
BuildRequires:  go(github.com/docker/go-events)
BuildRequires:  go(github.com/docker/go-metrics)
BuildRequires:  go(github.com/docker/go-units)
BuildRequires:  go(github.com/emicklei/go-restful/v3)
BuildRequires:  go(github.com/fsnotify/fsnotify)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/grpc-ecosystem/go-grpc-middleware)
BuildRequires:  go(github.com/grpc-ecosystem/go-grpc-prometheus)
BuildRequires:  go(github.com/intel/goresctrl)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/moby/locker)
BuildRequires:  go(github.com/moby/sys/mountinfo)
BuildRequires:  go(github.com/moby/sys/sequential)
BuildRequires:  go(github.com/moby/sys/signal)
BuildRequires:  go(github.com/moby/sys/symlink)
BuildRequires:  go(github.com/moby/sys/user)
BuildRequires:  go(github.com/moby/sys/userns)
BuildRequires:  go(github.com/opencontainers/go-digest)
BuildRequires:  go(github.com/opencontainers/image-spec)
BuildRequires:  go(github.com/opencontainers/runtime-spec)
BuildRequires:  go(github.com/opencontainers/runtime-tools)
BuildRequires:  go(github.com/opencontainers/selinux)
BuildRequires:  go(github.com/pelletier/go-toml)
BuildRequires:  go(github.com/prometheus/client_golang)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/tchap/go-patricia/v2)
BuildRequires:  go(github.com/urfave/cli)
BuildRequires:  go(github.com/vishvananda/netlink)
BuildRequires:  go(go.etcd.io/bbolt)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlptrace)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp)
BuildRequires:  go(go.opentelemetry.io/otel/sdk)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(google.golang.org/genproto)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(k8s.io/api)
BuildRequires:  go(k8s.io/apimachinery)
BuildRequires:  go(k8s.io/apiserver)
BuildRequires:  go(k8s.io/client-go)
BuildRequires:  go(k8s.io/component-base)
BuildRequires:  go(k8s.io/cri-api)
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/utils)
BuildRequires:  go(tags.cncf.io/container-device-interface)

Provides:       go(github.com/containerd/containerd) = %{version}

Requires:       go(dario.cat/mergo)
Requires:       go(github.com/Microsoft/go-winio)
Requires:       go(github.com/Microsoft/hcsshim)
Requires:       go(github.com/containerd/btrfs/v2)
Requires:       go(github.com/containerd/cgroups/v3)
Requires:       go(github.com/containerd/console)
Requires:       go(github.com/containerd/containerd/api)
Requires:       go(github.com/containerd/continuity)
Requires:       go(github.com/containerd/errdefs)
Requires:       go(github.com/containerd/fifo)
Requires:       go(github.com/containerd/go-cni)
Requires:       go(github.com/containerd/go-runc)
Requires:       go(github.com/containerd/log)
Requires:       go(github.com/containerd/nri)
Requires:       go(github.com/containerd/platforms)
Requires:       go(github.com/containerd/ttrpc)
Requires:       go(github.com/containerd/typeurl/v2)
Requires:       go(github.com/containernetworking/cni)
Requires:       go(github.com/containernetworking/plugins)
Requires:       go(github.com/coreos/go-systemd/v22)
Requires:       go(github.com/distribution/reference)
Requires:       go(github.com/docker/go-events)
Requires:       go(github.com/docker/go-metrics)
Requires:       go(github.com/docker/go-units)
Requires:       go(github.com/emicklei/go-restful/v3)
Requires:       go(github.com/fsnotify/fsnotify)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/grpc-ecosystem/go-grpc-middleware)
Requires:       go(github.com/grpc-ecosystem/go-grpc-prometheus)
Requires:       go(github.com/intel/goresctrl)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/moby/locker)
Requires:       go(github.com/moby/sys/mountinfo)
Requires:       go(github.com/moby/sys/sequential)
Requires:       go(github.com/moby/sys/signal)
Requires:       go(github.com/moby/sys/symlink)
Requires:       go(github.com/moby/sys/user)
Requires:       go(github.com/moby/sys/userns)
Requires:       go(github.com/opencontainers/go-digest)
Requires:       go(github.com/opencontainers/image-spec)
Requires:       go(github.com/opencontainers/runtime-spec)
Requires:       go(github.com/opencontainers/runtime-tools)
Requires:       go(github.com/opencontainers/selinux)
Requires:       go(github.com/pelletier/go-toml)
Requires:       go(github.com/prometheus/client_golang)
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(github.com/tchap/go-patricia/v2)
Requires:       go(github.com/urfave/cli)
Requires:       go(github.com/vishvananda/netlink)
Requires:       go(go.etcd.io/bbolt)
Requires:       go(go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc)
Requires:       go(go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/exporters/otlp/otlptrace)
Requires:       go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc)
Requires:       go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp)
Requires:       go(go.opentelemetry.io/otel/sdk)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)
Requires:       go(google.golang.org/genproto)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)
Requires:       go(k8s.io/api)
Requires:       go(k8s.io/apimachinery)
Requires:       go(k8s.io/apiserver)
Requires:       go(k8s.io/client-go)
Requires:       go(k8s.io/component-base)
Requires:       go(k8s.io/cri-api)
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/utils)
Requires:       go(tags.cncf.io/container-device-interface)
# Do not add Requires on containerd/{aufs,zfs,imgcrypt} here: they import
# containerd v1, and OBS expands runtime Requires during BuildRequires
# resolution, which would create an unbuildable bootstrap cycle.

%description
This package provides the reusable Go v1 source tree for containerd (including
remotes, content, images, and snapshots) used by Kubernetes ecosystem tools
such as Helm.

%prep -a
# api/ is a separate subpackage owned by containerd (api module); drop bundled vendor/ tree.
rm -rf api vendor

# Adapt containerd v1.7.32 call sites to system runtime-spec, containerd/api 1.12+, and go-runc.
sed -i 's/s\.Linux\.Resources\.Pids\.Limit = limit/s.Linux.Resources.Pids.Limit = \&limit/' oci/spec_opts.go
sed -i \
    -e 's/v1\.EventsService/v1.TTRPCEventsService/g' \
    -e 's/v1\.NewEventsClient(/v1.NewTTRPCEventsClient(/g' \
    pkg/ttrpcutil/client.go
sed -i 's/"sync"/"runtime"\n\t"sync"/' sys/reaper/reaper_unix.go
cat <<'EOF' >> sys/reaper/reaper_unix.go

func (m *Monitor) StartLocked(c *exec.Cmd) (chan runc.Exit, error) {
	runtime.LockOSThread()
	defer runtime.UnlockOSThread()
	return m.Start(c)
}
EOF
cat <<'EOF' >> sandbox/bridge.go

func (g *grpcBridge) UpdateSandbox(ctx context.Context, request *api.UpdateSandboxRequest) (*api.UpdateSandboxResponse, error) {
	return g.client.UpdateSandbox(ctx, request)
}
EOF
cat <<'EOF' >> runtime/v2/runc/pause/sandbox.go

func (p *pauseService) UpdateSandbox(ctx context.Context, req *api.UpdateSandboxRequest) (*api.UpdateSandboxResponse, error) {
	return &api.UpdateSandboxResponse{}, nil
}
EOF
sed -i \
    -e 's/shimapi\.TaskService/shimapi.TTRPCTaskService/g' \
    -e 's/shimapi\.RegisterTaskService/shimapi.RegisterTTRPCTaskService/g' \
    -e 's/t\.TaskService/t.TTRPCTaskService/g' \
    runtime/v2/shim/shim.go
sed -i 's/File_github_com_containerd_containerd_api_types_fieldpath_proto/File_types_fieldpath_proto/g' \
    protobuf/plugin/fieldpath.go
sed -i 's/File_github_com_containerd_containerd_api_types_runc_options_oci_proto/File_types_runc_options_oci_proto/g' \
    runtime/v2/runc/options/doc.go
sed -i 's/apittrpc\.RegisterEventsService/apittrpc.RegisterTTRPCEventsService/g' \
    services/events/service.go
sed -i 's/linux\.Marshal()/proto.Marshal(linux)/g' \
    cmd/ctr/commands/tasks/metrics.go
sed -i 's/resp\.Image\.Size()/resp.Image.Size/g' \
    integration/remote/remote_image.go
sed -i 's/taskAPI\.TaskService/taskAPI.TTRPCTaskService/g' \
    runtime/v2/runc/v1/service.go
sed -i \
    -e 's/taskAPI\.TaskService/taskAPI.TTRPCTaskService/g' \
    -e 's/taskAPI\.RegisterTaskService/taskAPI.RegisterTTRPCTaskService/g' \
    runtime/v2/runc/task/service.go
sed -i \
    -e 's/task\.TaskService/task.TTRPCTaskService/g' \
    -e 's/task\.NewTaskClient(/task.NewTTRPCTaskClient(/g' \
    cmd/ctr/commands/shim/shim.go
sed -i 's/task\.TaskService/task.TTRPCTaskService/g' runtime/v2/shim.go
sed -i \
    -e 's/v2\.TaskService/v2.TTRPCTaskService/g' \
    -e 's/v2\.NewTaskClient(/v2.NewTTRPCTaskClient(/g' \
    runtime/v2/bridge.go
sed -i 's/taskAPI\.TaskService/taskAPI.TTRPCTaskService/g' runtime/v2/example/example.go
sed -i \
    -e 's/shimapi\.TaskService/shimapi.TTRPCTaskService/g' \
    -e 's/\bTaskService:/TTRPCTaskService:/g' \
    runtime/v2/runc/v2/service.go

%files
%doc README.md
%license LICENSE NOTICE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
