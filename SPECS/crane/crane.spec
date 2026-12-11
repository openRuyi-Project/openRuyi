# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-containerregistry
%define go_import_path  github.com/google/go-containerregistry

Name:           crane
Version:        0.22.1
Release:        %autorelease
Summary:        CLI tools and Go library for interacting with container registries
License:        Apache-2.0
URL:            https://github.com/google/go-containerregistry
#!RemoteAsset:  sha256:a52cc7d61f8b2f043b7f0be1febecead5fceb791543c4790d699440f12d6b370
Source0:        https://github.com/google/go-containerregistry/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golangmodules

# Skip depcheck tests, TestPingHttpFallback (Go 1.26 HTTP error wording), and hardcoded gzip layer digest assertions.
BuildOption(check):  -short -skip '^(TestLayer|TestImage|Example|TestAppendStreamableLayer|TestWriteLayer_Progress_(Retry|Error)|TestStreamLayer|TestUploadOneStreamedLayer|TestPingHttpFallback|TestStreamVsBuffer|TestLargeStream|TestStreamableLayerFromTarball|TestBundleMultiple)$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/docker/cli)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/moby/docker-image-spec)
BuildRequires:  go(github.com/moby/moby/api)
BuildRequires:  go(github.com/moby/moby/client)
BuildRequires:  go(github.com/opencontainers/go-digest)
BuildRequires:  go(github.com/opencontainers/image-spec)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/tools)

%description
crane and gcrane are command-line utilities from the go-containerregistry
project for inspecting, copying, mutating, and managing OCI and Docker
container images in remote registries.

%package     -n go-github-google-go-containerregistry
Summary:        Go library for interacting with container registries and OCI images
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/docker/cli)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/moby/docker-image-spec)
Requires:       go(github.com/moby/moby/api)
Requires:       go(github.com/moby/moby/client)
Requires:       go(github.com/opencontainers/go-digest)
Requires:       go(github.com/opencontainers/image-spec)
Requires:       go(github.com/spf13/cobra)
Requires:       go(golang.org/x/oauth2)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/tools)

%description -n go-github-google-go-containerregistry
This package provides the reusable Go modules and packages from
github.com/google/go-containerregistry for working with OCI images, indexes,
descriptors, transports, and registry keychains.

%prep -a
# Remove vendored dependencies and nested Kubernetes/cloud-provider authn submodules.
rm -rf vendor cmd/krane pkg/authn/k8schain pkg/authn/kubernetes
%go_prep

%build -a
%go_common
export GOFLAGS="-buildmode=pie -trimpath"
cd %{_builddir}/go/src/%{go_import_path}
for bin in crane gcrane; do
    %__go build %{go_build_flags_default} \
        -ldflags "-X %{go_import_path}/cmd/crane/cmd.Version=v%{version} -X %{go_import_path}/pkg/v1/remote/transport.Version=%{version}" \
        -o %{_builddir}/${bin} ./cmd/${bin}
done

%install -a
install -D -m 0755 %{_builddir}/crane %{buildroot}%{_bindir}/crane
install -D -m 0755 %{_builddir}/gcrane %{buildroot}%{_bindir}/gcrane
install -d %{buildroot}%{bash_completions_dir} %{buildroot}%{zsh_completions_dir} %{buildroot}%{fish_completions_dir}
%{_builddir}/crane completion bash > %{buildroot}%{bash_completions_dir}/crane
%{_builddir}/crane completion zsh > %{buildroot}%{zsh_completions_dir}/_crane
%{_builddir}/crane completion fish > %{buildroot}%{fish_completions_dir}/crane.fish
%{_builddir}/gcrane completion bash > %{buildroot}%{bash_completions_dir}/gcrane
%{_builddir}/gcrane completion zsh > %{buildroot}%{zsh_completions_dir}/_gcrane
%{_builddir}/gcrane completion fish > %{buildroot}%{fish_completions_dir}/gcrane.fish

%check -p
%{buildroot}%{_bindir}/crane version
%{buildroot}%{_bindir}/gcrane version

%files
%doc README.md
%license LICENSE
%{_bindir}/crane
%{_bindir}/gcrane
%{bash_completions_dir}/crane
%{bash_completions_dir}/gcrane
%{zsh_completions_dir}/_crane
%{zsh_completions_dir}/_gcrane
%{fish_completions_dir}/crane.fish
%{fish_completions_dir}/gcrane.fish

%files -n go-github-google-go-containerregistry
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
