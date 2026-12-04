# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           kustomize
%define go_import_path  sigs.k8s.io/kustomize
%define ver_submod      0.21.1

Name:           kustomize
Version:        5.8.1
Release:        %autorelease
Summary:        Customize Kubernetes YAML configuration
License:        Apache-2.0
URL:            https://github.com/kubernetes-sigs/kustomize
#!RemoteAsset:  sha256:4ea5a974c46ad6efcde4fd9c339ab1bd278a80b6872dda2d1a366936e4638475
Source0:        %{url}/archive/refs/tags/kustomize/v%{version}.tar.gz#/%{_name}-kustomize-%{version}.tar.gz
#!RemoteAsset:  sha256:f13268da61a1edd772d744007f9ab865c18a9095eada8bee3db15163084497c6
Source1:        %{url}/archive/refs/tags/api/v%{ver_submod}.tar.gz#/%{_name}-api-%{ver_submod}.tar.gz
#!RemoteAsset:  sha256:e8ec9e756d9861acce30326f95a0b92f85d145be62699ab09d5ca4a69526207f
Source2:        %{url}/archive/refs/tags/kyaml/v%{ver_submod}.tar.gz#/%{_name}-kyaml-%{ver_submod}.tar.gz
#!RemoteAsset:  sha256:7cae521c7072ad33276035db80f7a309220f66435a78cee139d50fe62653ec51
Source3:        %{url}/archive/refs/tags/cmd/config/v%{ver_submod}.tar.gz#/%{_name}-cmd-config-%{ver_submod}.tar.gz
BuildSystem:    golang

BuildOption(prep):  -n %{_name}-kustomize-v%{version}

BuildRequires:  go
Requires:       git
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/blang/semver/v4)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/go-errors/errors)
BuildRequires:  go(github.com/google/gnostic-models)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/monochromegane/go-gitignore)
BuildRequires:  go(github.com/sergi/go-diff)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/xlab/treeprint)
BuildRequires:  go(go.uber.org/goleak)
BuildRequires:  go(go.yaml.in/yaml/v2)
BuildRequires:  go(go.yaml.in/yaml/v3)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(gopkg.in/evanphx/json-patch.v4)
BuildRequires:  go(gopkg.in/inf.v0)
BuildRequires:  go(gopkg.in/yaml.v3)
BuildRequires:  go(k8s.io/kube-openapi)
BuildRequires:  go(sigs.k8s.io/yaml)

%description
Kustomize lets users customize raw, template-free Kubernetes YAML manifests,
preserving the original manifests cleanly for multiple environments.

%package     -n go-sigs-k8s-kustomize
Summary:        Go libraries for Kustomize v5, api, kyaml, and cmd/config
BuildArch:      noarch
Provides:       go(sigs.k8s.io/kustomize/kustomize/v5) = %{version}
Provides:       go(sigs.k8s.io/kustomize/api) = %{ver_submod}
Provides:       go(sigs.k8s.io/kustomize/kyaml) = %{ver_submod}
Provides:       go(sigs.k8s.io/kustomize/cmd/config) = %{ver_submod}

Requires:       go(github.com/blang/semver/v4)
Requires:       go(github.com/go-errors/errors)
Requires:       go(github.com/google/gnostic-models)
Requires:       go(github.com/monochromegane/go-gitignore)
Requires:       go(github.com/sergi/go-diff)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)
Requires:       go(github.com/xlab/treeprint)
Requires:       go(go.yaml.in/yaml/v2)
Requires:       go(go.yaml.in/yaml/v3)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/text)
Requires:       go(google.golang.org/protobuf)
Requires:       go(gopkg.in/evanphx/json-patch.v4)
Requires:       go(gopkg.in/inf.v0)
Requires:       go(gopkg.in/yaml.v3)
Requires:       go(k8s.io/kube-openapi)
Requires:       go(sigs.k8s.io/yaml)

%description -n go-sigs-k8s-kustomize
This package provides the reusable Go source modules from kubernetes-sigs/kustomize
(kustomize/v5, api, kyaml, and cmd/config), each unpacked from its pinned
upstream release tag archive.

%prep -a
# Assemble each Kustomize Go module from its exact release tag tarball.
rm -rf api kyaml cmd/config
mv kustomize kustomize-v5-src
install -d api cmd/config kyaml kustomize
mv kustomize-v5-src kustomize/v5
shopt -s dotglob
tar -xf %{SOURCE1} --strip-components=2 -C api kustomize-api-v%{ver_submod}/api
tar -xf %{SOURCE2} --strip-components=2 -C kyaml kustomize-kyaml-v%{ver_submod}/kyaml
tar -xf %{SOURCE3} --strip-components=3 -C cmd/config kustomize-cmd-config-v%{ver_submod}/cmd/config
shopt -u dotglob
# Refresh GOPATH mirror prepared by golang buildsystem so all submodules map properly.
rm -rf %{_builddir}/go/src/%{go_import_path}
install -d %{_builddir}/go/src/sigs.k8s.io
ln -snf "$(pwd)" %{_builddir}/go/src/%{go_import_path}

%build
%go_common
export GOTOOLCHAIN=local
export GOCACHE=%{_builddir}/go-build-cache
(
    cd kustomize/v5
    %{__go} build -trimpath \
        -ldflags "-s -w -X sigs.k8s.io/kustomize/api/provenance.version=kustomize/v%{version}" \
        -o ../../bin/%{_name} .
)

%install
install -Dpm0755 bin/%{_name} %{buildroot}%{_bindir}/%{_name}
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}
for sub in api cmd kyaml kustomize; do
    cp -a "$sub" %{buildroot}%{go_sys_gopath}/%{go_import_path}/"$sub"
done

%check
%go_common
export GOTOOLCHAIN=local
export GOCACHE=%{_builddir}/go-build-cache
%{buildroot}%{_bindir}/%{_name} version
# Pluginator/hack tests invoke external generators and cmd/config e2e needs docker.
for sub in kyaml kustomize/v5; do
    (
        cd %{_builddir}/go/src/%{go_import_path}/$sub
        %{__go} test -vet=off ./...
    )
done
# GOPATH mode reports "(devel)"/"unknown" instead of module build info in provenance/managed-by tests,
# and remote loader/localizer tests require live network access and git CLI in the offline sandbox.
(
    cd %{_builddir}/go/src/%{go_import_path}/api
    %{__go} test -vet=off -skip '^TestProvenance_(Short|Semver)$|^TestGetProvenance$|^TestAddManagedbyLabel$|^TestNewRemoteLoaderDoesNotExist$|^TestLoaderHTTPMalformedURL$|^TestAccumulateResourcesErrors$/^(remote|local)_file_qualifies_as_repo$|^TestCustomOpenApiField(BasicUsage|FromBase|FromOverlay)WithRemoteSchema$|^TestAnnoOriginRemoteBuiltin(Generator|Transformer)$|^TestRemoteLoad_(LocalProtocol|RemoteProtocols)$|^TestRemoteTargetDefaultDst$|^TestBadArgs$/^non-empty_scope$|^TestRemoteFile$|^TestRemoteRoot$|^TestNestedRemoteRoots$|^TestResourcesRepoNotFile$|^TestRemoteRootNoRef$|^TestExistingCacheDir$' ./...
)
(
    cd %{_builddir}/go/src/%{go_import_path}/cmd/config
    %{__go} test -vet=off $(%{__go} list ./... | grep -v '/internal/commands/e2e$')
)

%files
%doc README.md
%license LICENSE
%{_bindir}/%{_name}

%files -n go-sigs-k8s-kustomize
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
