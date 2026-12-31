# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           kube-state-metrics
%define go_import_path  k8s.io/kube-state-metrics/v2
%define git_commit      2ef24549bff9865db214ccb03cc36f1fc214d1be

Name:           kube-state-metrics
Version:        2.19.0
Release:        %autorelease
Summary:        Prometheus exporter for Kubernetes object state
License:        Apache-2.0
URL:            https://github.com/kubernetes/kube-state-metrics
#!RemoteAsset:  sha256:a6002c99fdab12231adc3d9637b98042dc4afb63823ef72818265611f80f20a8
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildSystem:    golang

# https://github.com/kubernetes/kube-state-metrics/commit/e9b9399b9f7954a7a62b9d1e79d05a84f03f6ad7
Patch0:         1000-use-automemlimit-v1-set.patch
# https://github.com/kubernetes/kube-state-metrics/pull/2965
Patch1:         1001-support-client-go-0.36-store.patch

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go >= 1.26
BuildRequires:  go-rpm-macros >= 0.5
BuildRequires:  go(github.com/KimMachineGun/automemlimit) >= 1.0.0
BuildRequires:  go(github.com/dgryski/go-jump)
BuildRequires:  go(github.com/dlclark/regexp2)
BuildRequires:  go(github.com/fsnotify/fsnotify)
BuildRequires:  go(github.com/go-logr/logr)
BuildRequires:  go(github.com/gobuffalo/flect)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/netresearch/go-cron)
BuildRequires:  go(github.com/oklog/run)
BuildRequires:  go(github.com/prometheus/client_golang)
BuildRequires:  go(github.com/prometheus/client_model)
BuildRequires:  go(github.com/prometheus/common)
BuildRequires:  go(github.com/prometheus/exporter-toolkit)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/viper)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(k8s.io/api)
BuildRequires:  go(k8s.io/apimachinery)
BuildRequires:  go(k8s.io/client-go) >= 0.36.1
BuildRequires:  go(k8s.io/component-base)
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/sample-controller)
BuildRequires:  go(k8s.io/utils)
BuildRequires:  go(sigs.k8s.io/controller-runtime)
BuildRequires:  go(sigs.k8s.io/yaml)

%description
kube-state-metrics watches the Kubernetes API and exposes the state of
Kubernetes objects in the Prometheus text format. It reports metrics for
objects such as deployments, pods, and nodes.

%build
%go_common
export CGO_ENABLED=0
client_go_version="$(rpm -qf --qf '%%{VERSION}' %{go_sys_gopath}/k8s.io/client-go/kubernetes/clientset.go)"
# CronJob metrics need named time zones in minimal runtime images.
%{__go} build %{go_build_flags_default} -tags timetzdata -trimpath -buildvcs=false \
    -ldflags "-X github.com/prometheus/common/version.Version=v%{version} \
    -X github.com/prometheus/common/version.Revision=%{git_commit} \
    -X %{go_import_path}/pkg/app.ClientGoVersion=v${client_go_version}" \
    -o %{name} %{go_import_path}

%check
./%{name} version
%go_common
cd %{_builddir}/go/src/%{go_import_path}
# End-to-end tests require a running Kubernetes cluster.
CGO_ENABLED=0 %{__go} test -tags timetzdata . ./internal/... ./pkg/...

%files
%doc README.md CHANGELOG.md
%license LICENSE
%{_bindir}/%{name}

%changelog
%autochangelog
