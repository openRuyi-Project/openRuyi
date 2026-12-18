# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           controller-runtime
%define go_import_path  sigs.k8s.io/controller-runtime

Name:           go-k8s-sigs-controller-runtime
Version:        0.24.1
Release:        %autorelease
Summary:        Go libraries for Kubernetes controllers
License:        Apache-2.0
URL:            https://github.com/kubernetes-sigs/controller-runtime
#!RemoteAsset:  sha256:48cbc1c71f28c2a2cf533622c7b887724d2dc43930379d8667132bc21356c0a7
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# https://github.com/gomodules/jsonpatch/tree/v2.5.0
Patch0:         1000-adapt-webhook-tests-to-packaged-dependencies.patch
# https://kubernetes.io/docs/concepts/overview/kubernetes-api/#discovery-api
Patch1:         1001-run-discovery-envtest-offline.patch
# https://github.com/kubernetes-sigs/controller-runtime/blob/v0.24.1/pkg/envtest/binaries_test.go
Patch2:         1002-add-riscv64-envtest-download-fixtures.patch
# https://github.com/kubernetes-sigs/controller-runtime/blob/v0.24.1/pkg/internal/recorder/recorder_integration_test.go
Patch3:         1003-check-published-events-without-watch-race.patch

BuildRequires:  etcd
BuildRequires:  kubernetes
BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/evanphx/json-patch/v5)
BuildRequires:  go(github.com/fsnotify/fsnotify)
BuildRequires:  go(github.com/go-logr/logr)
BuildRequires:  go(github.com/go-logr/zapr)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/gofuzz)
BuildRequires:  go(github.com/onsi/ginkgo/v2)
BuildRequires:  go(github.com/onsi/gomega)
BuildRequires:  go(github.com/prometheus/client_golang)
BuildRequires:  go(github.com/prometheus/client_model)
BuildRequires:  go(go.uber.org/goleak)
BuildRequires:  go(go.uber.org/zap)
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(gomodules.xyz/jsonpatch/v2) >= 2.5.0
BuildRequires:  go(gopkg.in/evanphx/json-patch.v4)
BuildRequires:  go(k8s.io/api)
BuildRequires:  go(k8s.io/apiextensions-apiserver)
BuildRequires:  go(k8s.io/apimachinery)
BuildRequires:  go(k8s.io/apiserver)
BuildRequires:  go(k8s.io/client-go)
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/utils)
BuildRequires:  go(sigs.k8s.io/structured-merge-diff/v6)
BuildRequires:  go(sigs.k8s.io/yaml)

Provides:       go(sigs.k8s.io/controller-runtime) = %{version}

Requires:       go(github.com/evanphx/json-patch/v5)
Requires:       go(github.com/fsnotify/fsnotify)
Requires:       go(github.com/go-logr/logr)
Requires:       go(github.com/go-logr/zapr)
Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/onsi/gomega)
Requires:       go(github.com/prometheus/client_golang)
Requires:       go(go.uber.org/zap)
Requires:       go(golang.org/x/mod)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)
Requires:       go(gomodules.xyz/jsonpatch/v2)
Requires:       go(gopkg.in/evanphx/json-patch.v4)
Requires:       go(k8s.io/api)
Requires:       go(k8s.io/apiextensions-apiserver)
Requires:       go(k8s.io/apimachinery)
Requires:       go(k8s.io/apiserver)
Requires:       go(k8s.io/client-go)
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/utils)
Requires:       go(sigs.k8s.io/structured-merge-diff/v6)
Requires:       go(sigs.k8s.io/yaml)

%description
Controller Runtime provides clients, caches, reconcilers, webhook
handlers, and metrics support for Kubernetes controllers.

%prep -a
# setup-envtest is a standalone command in a separate upstream Go module.
rm -rf tools/setup-envtest

# Use the packaged control-plane binaries for the envtest suites.
%check -p
export KUBEBUILDER_ASSETS=%{_bindir}
# The package is noarch, but the etcd fixture runs on the build host.
if [ "$(uname -m)" = riscv64 ]; then
    export ETCD_UNSUPPORTED_ARCH=riscv64
fi

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
