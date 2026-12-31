# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           kubectl
%define go_import_path  k8s.io/kubectl

Name:           go-k8s-kubectl
Version:        0.36.2
Release:        %autorelease
Summary:        Kubernetes kubectl command packages and client libraries
License:        Apache-2.0
URL:            https://github.com/kubernetes/kubectl
#!RemoteAsset:  sha256:e1c5a7c866bbaa681f88c3274b2241986d7af90196939e3dff452ac8e89e3571
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(check):  -vet=off

BuildRequires:  curl
BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/MakeNowJust/heredoc)
BuildRequires:  go(github.com/chai2010/gettext-go)
BuildRequires:  go(github.com/distribution/reference)
BuildRequires:  go(github.com/exponent-io/jsonpath)
BuildRequires:  go(github.com/fatih/camelcase)
BuildRequires:  go(github.com/go-openapi/jsonreference)
BuildRequires:  go(github.com/google/gnostic-models)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/jonboulle/clockwork)
BuildRequires:  go(github.com/liggitt/tabwriter)
BuildRequires:  go(github.com/lithammer/dedent)
BuildRequires:  go(github.com/mitchellh/go-wordwrap)
BuildRequires:  go(github.com/moby/term)
BuildRequires:  go(github.com/onsi/ginkgo/v2)
BuildRequires:  go(github.com/onsi/gomega)
BuildRequires:  go(github.com/russross/blackfriday/v2)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.yaml.in/yaml/v2)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(gopkg.in/evanphx/json-patch.v4)
BuildRequires:  go(k8s.io/api)
BuildRequires:  go(k8s.io/apimachinery)
BuildRequires:  go(k8s.io/cli-runtime)
BuildRequires:  go(k8s.io/client-go)
BuildRequires:  go(k8s.io/component-base)
BuildRequires:  go(k8s.io/component-helpers)
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/kube-openapi)
BuildRequires:  go(k8s.io/metrics)
BuildRequires:  go(k8s.io/streaming)
BuildRequires:  go(k8s.io/utils)
BuildRequires:  go(sigs.k8s.io/json)
BuildRequires:  go(sigs.k8s.io/kustomize/kustomize/v5)
BuildRequires:  go(sigs.k8s.io/kustomize/kyaml)
BuildRequires:  go(sigs.k8s.io/randfill)
BuildRequires:  go(sigs.k8s.io/structured-merge-diff/v6)
BuildRequires:  go(sigs.k8s.io/yaml)

Provides:       go(k8s.io/kubectl) = %{version}

Requires:       go(github.com/MakeNowJust/heredoc)
Requires:       go(github.com/chai2010/gettext-go)
Requires:       go(github.com/distribution/reference)
Requires:       go(github.com/exponent-io/jsonpath)
Requires:       go(github.com/fatih/camelcase)
Requires:       go(github.com/go-openapi/jsonreference)
Requires:       go(github.com/google/gnostic-models)
Requires:       go(github.com/jonboulle/clockwork)
Requires:       go(github.com/liggitt/tabwriter)
Requires:       go(github.com/lithammer/dedent)
Requires:       go(github.com/mitchellh/go-wordwrap)
Requires:       go(github.com/moby/term)
Requires:       go(github.com/russross/blackfriday/v2)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)
Requires:       go(go.yaml.in/yaml/v2)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/text)
Requires:       go(gopkg.in/evanphx/json-patch.v4)
Requires:       go(k8s.io/api)
Requires:       go(k8s.io/apimachinery)
Requires:       go(k8s.io/cli-runtime)
Requires:       go(k8s.io/client-go)
Requires:       go(k8s.io/component-base)
Requires:       go(k8s.io/component-helpers)
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/kube-openapi)
Requires:       go(k8s.io/metrics)
Requires:       go(k8s.io/streaming)
Requires:       go(k8s.io/utils)
Requires:       go(sigs.k8s.io/json)
Requires:       go(sigs.k8s.io/kustomize/kustomize/v5)
Requires:       go(sigs.k8s.io/kustomize/kyaml)
Requires:       go(sigs.k8s.io/randfill)
Requires:       go(sigs.k8s.io/structured-merge-diff/v6)
Requires:       go(sigs.k8s.io/yaml)

%description
k8s.io/kubectl supplies the importable Go command and library packages used
by Kubernetes CLI tools such as Helm and k9s. (The /usr/bin/kubectl binary
is shipped by the kubernetes package.)

%files
%doc CONTRIBUTING.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
