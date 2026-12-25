# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           cli-runtime
%define go_import_path  k8s.io/cli-runtime

Name:           go-k8s-cli-runtime
Version:        0.36.2
Release:        %autorelease
Summary:        Helpers for Kubernetes command-line clients
License:        Apache-2.0
URL:            https://github.com/kubernetes/cli-runtime
#!RemoteAsset:  sha256:45c5a9361efbbecc33c70e6a68ff53eb06f6603b672709130da8d3e1b4516210
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/gnostic-models)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/liggitt/tabwriter)
BuildRequires:  go(github.com/moby/term)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.yaml.in/yaml/v2)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(gopkg.in/evanphx/json-patch.v4)
BuildRequires:  go(k8s.io/api)
BuildRequires:  go(k8s.io/apimachinery)
BuildRequires:  go(k8s.io/client-go)
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/kube-openapi)
BuildRequires:  go(k8s.io/utils)
BuildRequires:  go(sigs.k8s.io/kustomize/api)
BuildRequires:  go(sigs.k8s.io/kustomize/kyaml)
BuildRequires:  go(sigs.k8s.io/yaml)

Provides:       go(k8s.io/cli-runtime) = %{version}

Requires:       go(github.com/google/gnostic-models)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/liggitt/tabwriter)
Requires:       go(github.com/moby/term)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)
Requires:       go(go.yaml.in/yaml/v2)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/text)
Requires:       go(gopkg.in/evanphx/json-patch.v4)
Requires:       go(k8s.io/api)
Requires:       go(k8s.io/apimachinery)
Requires:       go(k8s.io/client-go)
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/kube-openapi)
Requires:       go(k8s.io/utils)
Requires:       go(sigs.k8s.io/kustomize/api)
Requires:       go(sigs.k8s.io/kustomize/kyaml)
Requires:       go(sigs.k8s.io/yaml)

%description
cli-runtime supplies resource builders, printers, and command-line helpers for
Kubernetes client-side tools and kubectl plugins.

%files
%doc CONTRIBUTING.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
