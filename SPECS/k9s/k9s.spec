# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           k9s
%define go_import_path  github.com/derailed/k9s

Name:           k9s
Version:        0.51.0
Release:        %autorelease
Summary:        Kubernetes CLI To Manage Your Clusters In Style
License:        Apache-2.0
URL:            https://github.com/derailed/k9s
#!RemoteAsset:  sha256:e2c3851c909b87f9cfafa262e426f4a89023ca4e745cba5cab6d0153f76e7dcd
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/adrg/xdg)
BuildRequires:  go(github.com/anchore/clio)
BuildRequires:  go(github.com/anchore/grype)
BuildRequires:  go(github.com/anchore/syft)
BuildRequires:  go(github.com/atotto/clipboard)
BuildRequires:  go(github.com/cenkalti/backoff/v4)
BuildRequires:  go(github.com/derailed/tcell/v2)
BuildRequires:  go(github.com/derailed/tview)
BuildRequires:  go(github.com/fatih/color)
BuildRequires:  go(github.com/fsnotify/fsnotify)
BuildRequires:  go(github.com/fvbommel/sortorder)
BuildRequires:  go(github.com/go-errors/errors)
BuildRequires:  go(github.com/itchyny/gojq)
BuildRequires:  go(github.com/karrick/godirwalk)
BuildRequires:  go(github.com/lmittmann/tint)
BuildRequires:  go(github.com/lucasb-eyer/go-colorful)
BuildRequires:  go(github.com/mattn/go-colorable)
BuildRequires:  go(github.com/mattn/go-runewidth)
BuildRequires:  go(github.com/olekukonko/tablewriter) >= 1.0
BuildRequires:  go(github.com/petergtz/pegomock)
BuildRequires:  go(github.com/rakyll/hey)
BuildRequires:  go(github.com/sahilm/fuzzy)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/xeipuuv/gojsonschema)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(gopkg.in/yaml.v3)
BuildRequires:  go(helm.sh/helm/v3)
BuildRequires:  go(k8s.io/api)
BuildRequires:  go(k8s.io/apiextensions-apiserver)
BuildRequires:  go(k8s.io/apimachinery)
BuildRequires:  go(k8s.io/cli-runtime)
BuildRequires:  go(k8s.io/client-go)
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/kubectl)
BuildRequires:  go(k8s.io/metrics)
BuildRequires:  go(sigs.k8s.io/yaml)

Requires:       %{_bindir}/kubectl

%description
K9s provides a terminal UI to interact with your Kubernetes clusters. The aim
of this project is to make it easier to navigate, observe and manage your
applications in the wild.

%package     -n go-github-derailed-k9s
Summary:        Go library for %{name}
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/adrg/xdg)
Requires:       go(github.com/anchore/clio)
Requires:       go(github.com/anchore/grype)
Requires:       go(github.com/anchore/syft)
Requires:       go(github.com/atotto/clipboard)
Requires:       go(github.com/cenkalti/backoff/v4)
Requires:       go(github.com/derailed/tcell/v2)
Requires:       go(github.com/derailed/tview)
Requires:       go(github.com/fatih/color)
Requires:       go(github.com/fsnotify/fsnotify)
Requires:       go(github.com/fvbommel/sortorder)
Requires:       go(github.com/go-errors/errors)
Requires:       go(github.com/itchyny/gojq)
Requires:       go(github.com/karrick/godirwalk)
Requires:       go(github.com/lmittmann/tint)
Requires:       go(github.com/lucasb-eyer/go-colorful)
Requires:       go(github.com/mattn/go-colorable)
Requires:       go(github.com/mattn/go-runewidth)
Requires:       go(github.com/olekukonko/tablewriter) >= 1.0
Requires:       go(github.com/petergtz/pegomock)
Requires:       go(github.com/rakyll/hey)
Requires:       go(github.com/sahilm/fuzzy)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/xeipuuv/gojsonschema)
Requires:       go(golang.org/x/exp)
Requires:       go(golang.org/x/text)
Requires:       go(gopkg.in/yaml.v3)
Requires:       go(helm.sh/helm/v3)
Requires:       go(k8s.io/api)
Requires:       go(k8s.io/apiextensions-apiserver)
Requires:       go(k8s.io/apimachinery)
Requires:       go(k8s.io/cli-runtime)
Requires:       go(k8s.io/client-go)
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/kubectl)
Requires:       go(k8s.io/metrics)
Requires:       go(sigs.k8s.io/yaml)

%description -n go-github-derailed-k9s
This package provides the reusable Go library source for
github.com/derailed/k9s.

%prep -a
%go_prep

%build
%{go_common}
cd %{_builddir}/go/src/%{go_import_path}
%{__go} build -ldflags "-X %{go_import_path}/cmd.version=%{version}" -o %{_builddir}/%{_name} .

%install
install -D -m 0755 %{_builddir}/%{_name} %{buildroot}%{_bindir}/%{_name}
%buildsystem_golangmodules_install

%files
%doc README.md
%license LICENSE
%{_bindir}/%{_name}

%files -n go-github-derailed-k9s
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
