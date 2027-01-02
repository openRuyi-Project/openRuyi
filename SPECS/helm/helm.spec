# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           helm
%define go_import_path  helm.sh/helm/v3
%define git_commit      8fb76d6ab555577e98e23b7500009537a471feee

Name:           helm
Version:        3.20.2
Release:        %autorelease
Summary:        The Kubernetes Package Manager
License:        Apache-2.0
URL:            https://github.com/helm/helm
#!RemoteAsset:  sha256:5c4a5f105e63aae7d2a059eb43351549fd4f870ef6756204fac2beae3198f248
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golangmodules
# Skip TestLintCmdWithKubeVersionFlag (k8s.io/client-go >= 0.36 removed autoscaling/v2beta1),
# TestRenderWithDNS (requires external DNS lookup for helm.sh), and TestVCSInstaller{NonExistentVersion,Update}
# (offline buildroot git clone DNS error is wrapped as "Unable to get repository" instead of matching t.Skip).
BuildOption(check):  -skip '^TestLintCmdWithKubeVersionFlag$|^TestRenderWithDNS$|^TestVCSInstallerNonExistentVersion$|^TestVCSInstallerUpdate$'

BuildRequires:  git
BuildRequires:  go
Requires:       git
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/AdaLogics/go-fuzz-headers)
BuildRequires:  go(github.com/BurntSushi/toml)
BuildRequires:  go(github.com/DATA-DOG/go-sqlmock)
BuildRequires:  go(github.com/Masterminds/semver/v3)
BuildRequires:  go(github.com/Masterminds/sprig/v3)
BuildRequires:  go(github.com/Masterminds/squirrel)
BuildRequires:  go(github.com/Masterminds/vcs)
BuildRequires:  go(github.com/asaskevich/govalidator)
BuildRequires:  go(github.com/containerd/containerd)
BuildRequires:  go(github.com/cyphar/filepath-securejoin)
BuildRequires:  go(github.com/distribution/distribution/v3)
BuildRequires:  go(github.com/evanphx/json-patch)
BuildRequires:  go(github.com/foxcpp/go-mockdns)
BuildRequires:  go(github.com/gobwas/glob)
BuildRequires:  go(github.com/gofrs/flock)
BuildRequires:  go(github.com/gosuri/uitable)
BuildRequires:  go(github.com/hashicorp/go-multierror)
BuildRequires:  go(github.com/jmoiron/sqlx)
BuildRequires:  go(github.com/lib/pq)
BuildRequires:  go(github.com/mattn/go-shellwords)
BuildRequires:  go(github.com/mitchellh/copystructure)
BuildRequires:  go(github.com/moby/term)
BuildRequires:  go(github.com/opencontainers/image-spec)
BuildRequires:  go(github.com/phayes/freeport)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/rubenv/sql-migrate)
BuildRequires:  go(github.com/santhosh-tekuri/jsonschema/v6)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(gopkg.in/yaml.v3)
BuildRequires:  go(k8s.io/api)
BuildRequires:  go(k8s.io/apiextensions-apiserver)
BuildRequires:  go(k8s.io/apimachinery)
BuildRequires:  go(k8s.io/apiserver)
BuildRequires:  go(k8s.io/cli-runtime)
BuildRequires:  go(k8s.io/client-go)
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/kubectl)
BuildRequires:  go(oras.land/oras-go/v2)
BuildRequires:  go(sigs.k8s.io/yaml)

%description
Helm is a tool for managing Charts. Charts are packages of pre-configured
Kubernetes resources.

%package     -n go-helm-sh-helm-v3
Summary:        Go library for %{name}
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/BurntSushi/toml)
Requires:       go(github.com/Masterminds/semver/v3)
Requires:       go(github.com/Masterminds/sprig/v3)
Requires:       go(github.com/Masterminds/squirrel)
Requires:       go(github.com/Masterminds/vcs)
Requires:       go(github.com/asaskevich/govalidator)
Requires:       go(github.com/containerd/containerd)
Requires:       go(github.com/cyphar/filepath-securejoin)
Requires:       go(github.com/distribution/distribution/v3)
Requires:       go(github.com/evanphx/json-patch)
Requires:       go(github.com/gobwas/glob)
Requires:       go(github.com/gofrs/flock)
Requires:       go(github.com/gosuri/uitable)
Requires:       go(github.com/hashicorp/go-multierror)
Requires:       go(github.com/jmoiron/sqlx)
Requires:       go(github.com/lib/pq)
Requires:       go(github.com/mattn/go-shellwords)
Requires:       go(github.com/mitchellh/copystructure)
Requires:       go(github.com/moby/term)
Requires:       go(github.com/opencontainers/image-spec)
Requires:       go(github.com/pkg/errors)
Requires:       go(github.com/rubenv/sql-migrate)
Requires:       go(github.com/santhosh-tekuri/jsonschema/v6)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/term)
Requires:       go(golang.org/x/text)
Requires:       go(gopkg.in/yaml.v3)
Requires:       go(k8s.io/api)
Requires:       go(k8s.io/apiextensions-apiserver)
Requires:       go(k8s.io/apimachinery)
Requires:       go(k8s.io/apiserver)
Requires:       go(k8s.io/cli-runtime)
Requires:       go(k8s.io/client-go)
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/kubectl)
Requires:       go(oras.land/oras-go/v2)
Requires:       go(sigs.k8s.io/yaml)

%description -n go-helm-sh-helm-v3
This package provides the reusable Go library source for helm.sh/helm/v3.

%prep -a
# k8s.io/client-go >= 0.36 fake clientset sets ListMeta.ResourceVersion on List().
sed -i '/clientAssertions.Equal(&responsePodList, podList)/i\	podList.ResourceVersion = ""' pkg/kube/client_test.go
%go_prep

%build
%{go_common}
cd %{_builddir}/go/src/%{go_import_path}
k8s_ver="$(rpm -q --qf '%%{VERSION}\n' --whatprovides 'go(k8s.io/client-go)' | head -n1)"
IFS=. read -r k8s_v0 k8s_minor _ <<<"$k8s_ver"
k8s_major="$(( k8s_v0 + 1 ))"
%{__go} build -trimpath \
    -ldflags "-s -w \
        -X %{go_import_path}/internal/version.version=v%{version} \
        -X %{go_import_path}/internal/version.metadata= \
        -X %{go_import_path}/internal/version.gitCommit=%{git_commit} \
        -X %{go_import_path}/internal/version.gitTreeState=clean \
        -X %{go_import_path}/pkg/lint/rules.k8sVersionMajor=${k8s_major} \
        -X %{go_import_path}/pkg/lint/rules.k8sVersionMinor=${k8s_minor} \
        -X %{go_import_path}/pkg/chartutil.k8sVersionMajor=${k8s_major} \
        -X %{go_import_path}/pkg/chartutil.k8sVersionMinor=${k8s_minor}" \
    -o %{_builddir}/%{_name} ./cmd/%{_name}

%install
install -D -m 0755 %{_builddir}/%{_name} %{buildroot}%{_bindir}/%{_name}
%buildsystem_golangmodules_install

%check -a
%{go_common}
cd %{_builddir}/go/src/%{go_import_path}
k8s_ver="$(rpm -q --qf '%%{VERSION}\n' --whatprovides 'go(k8s.io/client-go)' | head -n1)"
IFS=. read -r k8s_v0 k8s_minor _ <<<"$k8s_ver"
k8s_major="$(( k8s_v0 + 1 ))"
got_ver="$(%{buildroot}%{_bindir}/%{_name} version --template '{{.Version}} {{.GitCommit}} {{.GitTreeState}}')"
test "$got_ver" = "v%{version} %{git_commit} clean"
%{__go} test -run '^TestHelmCreateChart_CheckDeprecatedWarnings$' ./pkg/lint/ \
    -ldflags "-X %{go_import_path}/pkg/lint/rules.k8sVersionMajor=${k8s_major} -X %{go_import_path}/pkg/lint/rules.k8sVersionMinor=${k8s_minor}"
tmpchart="$(mktemp -d)"
export HELM_CACHE_HOME="$tmpchart/cache" HELM_CONFIG_HOME="$tmpchart/config" HELM_DATA_HOME="$tmpchart/data"
%{buildroot}%{_bindir}/%{_name} create "$tmpchart/capcheck" >/dev/null
cat <<'EOC' > "$tmpchart/capcheck/templates/capcheck.yaml"
apiVersion: v1
kind: ConfigMap
metadata:
  name: capcheck
data:
  kubeVersion: "{{ .Capabilities.KubeVersion.Version }}"
  helmVersion: "{{ .Capabilities.HelmVersion.Version }}"
EOC
rendered="$(%{buildroot}%{_bindir}/%{_name} template capcheck "$tmpchart/capcheck" -s templates/capcheck.yaml)"
rm -rf "$tmpchart"
test "$k8s_major" = "1"
test "$k8s_minor" -ge 35
grep -q "kubeVersion: \"v1\.${k8s_minor}\.0\"" <<<"$rendered"
grep -q 'helmVersion: "v%{version}"' <<<"$rendered"

%files
%doc README.md
%license LICENSE
%{_bindir}/%{_name}

%files -n go-helm-sh-helm-v3
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
