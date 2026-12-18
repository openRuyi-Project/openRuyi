# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           grype
%define go_import_path  github.com/anchore/grype
# Exclude CLI, integration, and integration fixture trees requiring Docker daemon or pre-downloaded DB.
%define go_test_exclude %{shrink:
    %{go_import_path}/test/cli
    %{go_import_path}/test/integration
}
%define go_test_exclude_glob %{shrink:
    %{go_import_path}/test/integration/testdata/*
}

Name:           grype
Version:        0.110.0
Release:        %autorelease
Summary:        Vulnerability scanner for container images and filesystems
License:        Apache-2.0
URL:            https://github.com/anchore/grype
#!RemoteAsset:  sha256:3b0ddd75f0a7553e4f136a1eae585f542c5f769938c3b8d6a10908ef4b83b2b1
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golangmodules
# Skip TestSyftLocationExcludes requiring Docker daemon (stereoscope image fixture).
BuildOption(check):  -skip '^TestSyftLocationExcludes$'

BuildRequires:  git
BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/CycloneDX/cyclonedx-go)
BuildRequires:  go(github.com/Masterminds/semver/v3)
BuildRequires:  go(github.com/Masterminds/sprig/v3)
BuildRequires:  go(github.com/OneOfOne/xxhash)
BuildRequires:  go(github.com/acarl005/stripansi)
BuildRequires:  go(github.com/adrg/xdg)
BuildRequires:  go(github.com/anchore/bubbly)
BuildRequires:  go(github.com/anchore/clio)
BuildRequires:  go(github.com/anchore/fangs)
BuildRequires:  go(github.com/anchore/go-collections)
BuildRequires:  go(github.com/anchore/go-homedir)
BuildRequires:  go(github.com/anchore/go-logger)
BuildRequires:  go(github.com/anchore/go-version)
BuildRequires:  go(github.com/anchore/packageurl-go)
BuildRequires:  go(github.com/anchore/stereoscope)
BuildRequires:  go(github.com/anchore/syft)
BuildRequires:  go(github.com/aquasecurity/go-pep440-version)
BuildRequires:  go(github.com/araddon/dateparse)
BuildRequires:  go(github.com/bitnami/go-version)
BuildRequires:  go(github.com/bmatcuk/doublestar/v2)
BuildRequires:  go(github.com/charmbracelet/bubbletea)
BuildRequires:  go(github.com/charmbracelet/lipgloss)
BuildRequires:  go(github.com/dave/jennifer)
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/facebookincubator/nvdtools)
BuildRequires:  go(github.com/gabriel-vasile/mimetype)
BuildRequires:  go(github.com/gkampitakis/go-snaps)
BuildRequires:  go(github.com/glebarez/sqlite)
BuildRequires:  go(github.com/go-test/deep)
BuildRequires:  go(github.com/go-viper/mapstructure/v2)
BuildRequires:  go(github.com/gocsaf/csaf/v3)
BuildRequires:  go(github.com/gohugoio/hashstructure)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/go-containerregistry)
BuildRequires:  go(github.com/google/osv-scanner)
BuildRequires:  go(github.com/google/shlex)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/gookit/color)
BuildRequires:  go(github.com/hako/durafmt)
BuildRequires:  go(github.com/hashicorp/go-cleanhttp)
BuildRequires:  go(github.com/hashicorp/go-getter)
BuildRequires:  go(github.com/hashicorp/go-multierror)
BuildRequires:  go(github.com/iancoleman/strcase)
BuildRequires:  go(github.com/invopop/jsonschema)
BuildRequires:  go(github.com/jinzhu/copier)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/knqyf263/go-apk-version)
BuildRequires:  go(github.com/knqyf263/go-deb-version)
BuildRequires:  go(github.com/masahiro331/go-mvn-version)
BuildRequires:  go(github.com/mholt/archives)
BuildRequires:  go(github.com/moby/moby/client)
BuildRequires:  go(github.com/muesli/termenv)
BuildRequires:  go(github.com/olekukonko/tablewriter) >= 1.0
BuildRequires:  go(github.com/openvex/go-vex)
BuildRequires:  go(github.com/owenrumney/go-sarif)
BuildRequires:  go(github.com/pandatix/go-cvss)
BuildRequires:  go(github.com/scylladb/go-set)
BuildRequires:  go(github.com/sergi/go-diff)
BuildRequires:  go(github.com/spf13/afero)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/ulikunitz/xz)
BuildRequires:  go(github.com/umisama/go-cpe)
BuildRequires:  go(github.com/wagoodman/go-partybus)
BuildRequires:  go(github.com/wagoodman/go-presenter)
BuildRequires:  go(github.com/wagoodman/go-progress)
BuildRequires:  go(github.com/xi2/xz)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(gopkg.in/yaml.v3)
BuildRequires:  go(gorm.io/gorm)
BuildRequires:  xz
BuildRequires:  zstd

Requires:       xz
Requires:       zstd

%description
Grype is a vulnerability scanner for container images and filesystems.

%package     -n go-github-anchore-grype
Summary:        Go library for %{name}
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/CycloneDX/cyclonedx-go)
Requires:       go(github.com/Masterminds/semver/v3)
Requires:       go(github.com/Masterminds/sprig/v3)
Requires:       go(github.com/OneOfOne/xxhash)
Requires:       go(github.com/acarl005/stripansi)
Requires:       go(github.com/adrg/xdg)
Requires:       go(github.com/anchore/bubbly)
Requires:       go(github.com/anchore/clio)
Requires:       go(github.com/anchore/fangs)
Requires:       go(github.com/anchore/go-collections)
Requires:       go(github.com/anchore/go-homedir)
Requires:       go(github.com/anchore/go-logger)
Requires:       go(github.com/anchore/go-version)
Requires:       go(github.com/anchore/packageurl-go)
Requires:       go(github.com/anchore/stereoscope)
Requires:       go(github.com/anchore/syft)
Requires:       go(github.com/aquasecurity/go-pep440-version)
Requires:       go(github.com/araddon/dateparse)
Requires:       go(github.com/bitnami/go-version)
Requires:       go(github.com/bmatcuk/doublestar/v2)
Requires:       go(github.com/charmbracelet/bubbletea)
Requires:       go(github.com/charmbracelet/lipgloss)
Requires:       go(github.com/dustin/go-humanize)
Requires:       go(github.com/facebookincubator/nvdtools)
Requires:       go(github.com/gabriel-vasile/mimetype)
Requires:       go(github.com/glebarez/sqlite)
Requires:       go(github.com/go-viper/mapstructure/v2)
Requires:       go(github.com/gocsaf/csaf/v3)
Requires:       go(github.com/gohugoio/hashstructure)
Requires:       go(github.com/google/go-containerregistry)
Requires:       go(github.com/google/osv-scanner)
Requires:       go(github.com/google/shlex)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/gookit/color)
Requires:       go(github.com/hako/durafmt)
Requires:       go(github.com/hashicorp/go-cleanhttp)
Requires:       go(github.com/hashicorp/go-getter)
Requires:       go(github.com/hashicorp/go-multierror)
Requires:       go(github.com/iancoleman/strcase)
Requires:       go(github.com/invopop/jsonschema)
Requires:       go(github.com/jinzhu/copier)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/knqyf263/go-apk-version)
Requires:       go(github.com/knqyf263/go-deb-version)
Requires:       go(github.com/masahiro331/go-mvn-version)
Requires:       go(github.com/mholt/archives)
Requires:       go(github.com/moby/moby/client)
Requires:       go(github.com/muesli/termenv)
Requires:       go(github.com/olekukonko/tablewriter) >= 1.0
Requires:       go(github.com/openvex/go-vex)
Requires:       go(github.com/owenrumney/go-sarif)
Requires:       go(github.com/pandatix/go-cvss)
Requires:       go(github.com/scylladb/go-set)
Requires:       go(github.com/sergi/go-diff)
Requires:       go(github.com/spf13/afero)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/ulikunitz/xz)
Requires:       go(github.com/umisama/go-cpe)
Requires:       go(github.com/wagoodman/go-partybus)
Requires:       go(github.com/wagoodman/go-presenter)
Requires:       go(github.com/wagoodman/go-progress)
Requires:       go(github.com/xi2/xz)
Requires:       go(golang.org/x/exp)
Requires:       go(golang.org/x/text)
Requires:       go(golang.org/x/time)
Requires:       go(gopkg.in/yaml.v3)
Requires:       go(gorm.io/gorm)

%description -n go-github-anchore-grype
This package provides the reusable Go library source for
github.com/anchore/grype.

%prep -a
# Adapt shell completion listing from legacy docker/docker/client to Moby 29 moby/moby/client.
sed -i \
    -e '/"github\.com\/docker\/docker\/api\/types\/filters"/d' \
    -e '/"github\.com\/docker\/docker\/api\/types\/image"/d' \
    -e 's|"github\.com/docker/docker/client"|"github.com/moby/moby/client"|' \
    -e 's|client\.NewClientWithOpts(client\.FromEnv, client\.WithAPIVersionNegotiation())|client.New(client.FromEnv)|' \
    -e 's|imageListArgs := filters\.NewArgs()|imageListArgs := make(client.Filters)|' \
    -e 's|imageListArgs\.Add("dangling", "false")|imageListArgs.Add("dangling", "false")|' \
    -e 's|image\.ListOptions{All: false, Filters: imageListArgs}|client.ImageListOptions{All: false, Filters: imageListArgs}|' \
    -e 's|for _, image := range images {|for _, image := range images.Items {|' \
    cmd/grype/cli/commands/completion.go
# Use anchore/go-homedir in writer_test.go instead of removed docker/docker/pkg/homedir.
sed -i \
    -e 's|"github\.com/docker/docker/pkg/homedir"|homedir "github.com/anchore/go-homedir"|' \
    -e 's|homedir\.Get()|func() string { d, _ := homedir.Dir(); return d }()|' \
    internal/format/writer_test.go
%go_prep

%build
%{go_common}
cd %{_builddir}/go/src/%{go_import_path}
%{__go} build -o %{_builddir}/%{_name} ./cmd/%{_name}

%install
install -D -m 0755 %{_builddir}/%{_name} %{buildroot}%{_bindir}/%{_name}
%buildsystem_golangmodules_install

%check -p
# grype/internal/packagemetadata invokes `git rev-parse --show-toplevel` to locate repo root.
git -C %{_builddir}/go/src/%{go_import_path} init -q

%files
%doc README.md
%license LICENSE
%{_bindir}/%{_name}

%files -n go-github-anchore-grype
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
