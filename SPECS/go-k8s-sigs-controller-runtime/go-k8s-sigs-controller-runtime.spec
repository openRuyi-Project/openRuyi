# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           controller-runtime
%define go_import_path  sigs.k8s.io/controller-runtime

Name:           go-k8s-sigs-controller-runtime
Version:        0.25.0
Release:        %autorelease
Summary:        Libraries for Kubernetes controllers
License:        Apache-2.0
URL:            https://github.com/kubernetes-sigs/controller-runtime
#!RemoteAsset:  sha256:545d81993ef4018666a5dc702392bc24ec9bc59258fb4157c41b1b0abcb28d60
Source0:        https://github.com/kubernetes-sigs/controller-runtime/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

Patch2000:      2000-test-local-discovery-and-current-jsonpatch.patch
Patch2001:      2001-portable-envtest-fixtures.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  etcd
BuildRequires:  kubernetes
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
BuildRequires:  go(github.com/spf13/afero)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(go.uber.org/goleak)
BuildRequires:  go(go.uber.org/zap)
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(gomodules.xyz/jsonpatch/v2) >= 2.5.0
BuildRequires:  go(gopkg.in/evanphx/json-patch.v4)
BuildRequires:  go(k8s.io/api) >= 0.37.0
BuildRequires:  go(k8s.io/apiextensions-apiserver)
BuildRequires:  go(k8s.io/apimachinery) >= 0.37.0
BuildRequires:  go(k8s.io/apiserver)
BuildRequires:  go(k8s.io/client-go) >= 0.37.0
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/utils)
BuildRequires:  go(sigs.k8s.io/randfill)
BuildRequires:  go(sigs.k8s.io/structured-merge-diff/v6)
BuildRequires:  go(sigs.k8s.io/yaml)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/evanphx/json-patch/v5)
Requires:       go(github.com/fsnotify/fsnotify)
Requires:       go(github.com/go-logr/logr)
Requires:       go(github.com/go-logr/zapr)
Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/onsi/gomega)
Requires:       go(github.com/prometheus/client_golang)
Requires:       go(github.com/spf13/afero)
Requires:       go(github.com/spf13/pflag)
Requires:       go(go.uber.org/zap)
Requires:       go(golang.org/x/mod)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)
Requires:       go(gomodules.xyz/jsonpatch/v2) >= 2.5.0
Requires:       go(gopkg.in/evanphx/json-patch.v4)
Requires:       go(k8s.io/api) >= 0.37.0
Requires:       go(k8s.io/apiextensions-apiserver)
Requires:       go(k8s.io/apimachinery) >= 0.37.0
Requires:       go(k8s.io/apiserver)
Requires:       go(k8s.io/client-go) >= 0.37.0
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/utils)
Requires:       go(sigs.k8s.io/structured-merge-diff/v6)
Requires:       go(sigs.k8s.io/yaml)

%description
Controller-runtime provides managers, clients, caches and reconciliation
support for Kubernetes controllers.

%prep -a
# The separately versioned envtest downloader is development tooling. Use
# openRuyi's control-plane binaries to run the library integration tests.
rm -rf tools

%check -p
# Query Go because this source RPM has BuildArch: noarch.
export ETCD_UNSUPPORTED_ARCH="$(go env GOARCH)"
export KUBEBUILDER_ASSETS=%{_bindir}

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
