# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           syft
%define go_import_path  github.com/anchore/syft
# Exclude ruleguard analyzer fixture requiring quasilyte/go-ruleguard/dsl and integration/fixture go.mod scopes.
%define go_test_exclude %{shrink:
    %{go_import_path}/cmd/syft/internal/test/integration
    %{go_import_path}/test/cli
    %{go_import_path}/test/rules
}
%define go_test_exclude_glob %{shrink:
    %{go_import_path}/cmd/syft/internal/test/integration/testdata/*
    %{go_import_path}/syft/pkg/cataloger/golang/internal/gotestdata/*
    %{go_import_path}/syft/pkg/cataloger/golang/testdata/*
    %{go_import_path}/test/rules/*
}

Name:           syft
Version:        1.42.3
Release:        %autorelease
Summary:        CLI tool and library for generating Software Bill of Materials (SBOM)
License:        Apache-2.0
URL:            https://github.com/anchore/syft
#!RemoteAsset:  sha256:7de291a80bc8305a2d51d97247599ea7b097b0e08f08a2eafda9f2f0c3c4a200
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golangmodules
# -vet=off works around upstream fmt.Sprintf %%q on int64 in syft/file/search_result.go.
# Skip tests requiring Docker daemon (stereoscope image fixtures) or unbundled ghcr.io test-fixture-cache binaries.
BuildOption(check):  -vet=off -skip '^Test_EnvironmentTask$|^Test_findELFSecurityFeatures$|^Test_elfHasEntrypoint$|^Test_elfHasExports$|^Test_machoHasEntrypoint$|^Test_machoHasExports$|^Test_machoUniversal$|^Test_peHasEntrypoint$|^Test_peHasExports$|^TestDigestsCataloger_MixFileTypes$|^TestFileDigestCataloger_GivenCoordinates$|^TestFileMetadataCataloger$|^TestFileMetadataCataloger_GivenCoordinates$|^Test_allRegularFiles$|^TestCycloneDxImageEncoder$|^TestGithubImageEncoder$|^Test_EncodeDecodeCycle$|^TestAllLayersResolver_|^Test_imageAllLayersResolver_|^TestAllLayersImageResolver_|^Test_ContainerImageDeepSquash_|^TestImageSquashResolver_|^Test_imageSquashResolver_|^TestSquashImageResolver_|^TestSquashResolver_AllLocations$|^Test_Cataloger_DefaultClassifiers_PositiveCases_Image$|^Test_JavaBinaryImage$|^Test_ELFPackageCataloger$|^Test_PEPackageCataloger$|^Test_Cataloger_PositiveCases$/^redis-server$/^7\.2\.5$|^Test_Cataloger_PositiveCases$/^(python-slim-shared-libs|python-rhel-shared-libs|python3\.9|python-alpine-shared-libs|ruby-bullseye-shared-libs|ruby-shared-libs)$|^TestDpkgCataloger$|^TestDpkgArchiveCataloger$|^TestCataloger$|^TestDotnetDepsCataloger_regressions$|^Test_PackageCataloger_Binary$|^Test_getGOARCHFromBin$|^Test_parseGoSource_packageResolution$|^Test_extractDepsJSONFromBundle_Versions$|^Test_Read_DotNetDetection$|^TestParseJar$|^TestParseNestedJar$|^Test_parseJavaArchive_regressions$|^Test_deterministicMatchingPomProperties$|^Test_jarPomPropertyResolutionDoesNotPanic$|^TestParseNativeImage$|^Test_parseTarWrappedJavaArchive$|^Test_parseZipWrappedJavaArchive$|^Test_KernelCataloger$|^TestCataloger_Image$|^TestCataloger_Image_FilesListing$|^TestStoreCataloger_Image$|^Test_InterpreterCataloger$|^Test_PackageCataloger_SitePackageRelationships$|^Test_DBCataloger$|^TestParseRpmFiles$|^TestNewAuditBinaryCataloger$|^Test_StereoscopeImage_Exclusions$'

BuildRequires:  git
BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/BurntSushi/toml)
BuildRequires:  go(github.com/CycloneDX/cyclonedx-go)
BuildRequires:  go(github.com/Masterminds/semver/v3)
BuildRequires:  go(github.com/Masterminds/sprig/v3)
BuildRequires:  go(github.com/OneOfOne/xxhash)
BuildRequires:  go(github.com/acarl005/stripansi)
BuildRequires:  go(github.com/acobaugh/osrelease)
BuildRequires:  go(github.com/adrg/xdg)
BuildRequires:  go(github.com/anchore/bubbly)
BuildRequires:  go(github.com/anchore/clio)
BuildRequires:  go(github.com/anchore/fangs)
BuildRequires:  go(github.com/anchore/go-collections)
BuildRequires:  go(github.com/anchore/go-homedir)
BuildRequires:  go(github.com/anchore/go-logger)
BuildRequires:  go(github.com/anchore/go-macholibre)
BuildRequires:  go(github.com/anchore/go-rpmdb)
BuildRequires:  go(github.com/anchore/go-sync)
BuildRequires:  go(github.com/anchore/go-version)
BuildRequires:  go(github.com/anchore/packageurl-go)
BuildRequires:  go(github.com/anchore/stereoscope)
BuildRequires:  go(github.com/anmitsu/go-shlex)
BuildRequires:  go(github.com/aquasecurity/go-pep440-version)
BuildRequires:  go(github.com/bitnami/go-version)
BuildRequires:  go(github.com/blakesmith/ar)
BuildRequires:  go(github.com/bmatcuk/doublestar/v4)
BuildRequires:  go(github.com/cespare/xxhash/v2)
BuildRequires:  go(github.com/charmbracelet/bubbles)
BuildRequires:  go(github.com/charmbracelet/bubbletea)
BuildRequires:  go(github.com/charmbracelet/lipgloss)
BuildRequires:  go(github.com/dave/jennifer)
BuildRequires:  go(github.com/deitch/magic)
BuildRequires:  go(github.com/diskfs/go-diskfs)
BuildRequires:  go(github.com/distribution/reference)
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/elliotchance/phpserialize)
BuildRequires:  go(github.com/facebookincubator/nvdtools)
BuildRequires:  go(github.com/github/go-spdx/v2)
BuildRequires:  go(github.com/gkampitakis/go-snaps)
BuildRequires:  go(github.com/go-git/go-billy/v5)
BuildRequires:  go(github.com/go-git/go-git/v5)
BuildRequires:  go(github.com/go-test/deep)
BuildRequires:  go(github.com/go-viper/mapstructure/v2)
BuildRequires:  go(github.com/goccy/go-yaml)
BuildRequires:  go(github.com/gohugoio/hashstructure)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/go-containerregistry)
BuildRequires:  go(github.com/google/licensecheck)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/gookit/color)
BuildRequires:  go(github.com/gpustack/gguf-parser-go)
BuildRequires:  go(github.com/hashicorp/go-cleanhttp)
BuildRequires:  go(github.com/hashicorp/go-getter)
BuildRequires:  go(github.com/hashicorp/go-multierror)
BuildRequires:  go(github.com/hashicorp/hcl/v2)
BuildRequires:  go(github.com/iancoleman/strcase)
BuildRequires:  go(github.com/invopop/jsonschema)
BuildRequires:  go(github.com/jedib0t/go-pretty/v6)
BuildRequires:  go(github.com/jinzhu/copier)
BuildRequires:  go(github.com/kastenhq/goversion)
BuildRequires:  go(github.com/magiconair/properties)
BuildRequires:  go(github.com/mholt/archives)
BuildRequires:  go(github.com/moby/sys/mountinfo)
BuildRequires:  go(github.com/nix-community/go-nix)
BuildRequires:  go(github.com/olekukonko/tablewriter) >= 1.0
BuildRequires:  go(github.com/opencontainers/go-digest)
BuildRequires:  go(github.com/pb33f/ordered-map/v2)
BuildRequires:  go(github.com/pelletier/go-toml)
BuildRequires:  go(github.com/rust-secure-code/go-rustaudit)
BuildRequires:  go(github.com/saintfish/chardet)
BuildRequires:  go(github.com/sanity-io/litter)
BuildRequires:  go(github.com/sassoftware/go-rpmutils)
BuildRequires:  go(github.com/scylladb/go-set)
BuildRequires:  go(github.com/sergi/go-diff)
BuildRequires:  go(github.com/spdx/gordf)
BuildRequires:  go(github.com/spdx/tools-golang)
BuildRequires:  go(github.com/spf13/afero)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/ulikunitz/xz)
BuildRequires:  go(github.com/vbatts/go-mtree)
BuildRequires:  go(github.com/vifraa/gopom)
BuildRequires:  go(github.com/wagoodman/go-partybus)
BuildRequires:  go(github.com/wagoodman/go-progress)
BuildRequires:  go(github.com/wk8/go-ordered-map/v2)
BuildRequires:  go(github.com/xeipuuv/gojsonschema)
BuildRequires:  go(github.com/zyedidia/generic)
BuildRequires:  go(go.uber.org/goleak)
BuildRequires:  go(go.yaml.in/yaml/v3)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(gopkg.in/yaml.v3)
BuildRequires:  go(modernc.org/sqlite)
BuildRequires:  zip

%description
Syft is a CLI tool and Go library for generating a Software Bill of Materials
(SBOM) from container images and filesystems.

%package     -n go-github-anchore-syft
Summary:        Go library for %{name}
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/BurntSushi/toml)
Requires:       go(github.com/CycloneDX/cyclonedx-go)
Requires:       go(github.com/Masterminds/semver/v3)
Requires:       go(github.com/Masterminds/sprig/v3)
Requires:       go(github.com/OneOfOne/xxhash)
Requires:       go(github.com/acarl005/stripansi)
Requires:       go(github.com/acobaugh/osrelease)
Requires:       go(github.com/adrg/xdg)
Requires:       go(github.com/anchore/bubbly)
Requires:       go(github.com/anchore/clio)
Requires:       go(github.com/anchore/fangs)
Requires:       go(github.com/anchore/go-collections)
Requires:       go(github.com/anchore/go-homedir)
Requires:       go(github.com/anchore/go-logger)
Requires:       go(github.com/anchore/go-macholibre)
Requires:       go(github.com/anchore/go-rpmdb)
Requires:       go(github.com/anchore/go-sync)
Requires:       go(github.com/anchore/go-version)
Requires:       go(github.com/anchore/packageurl-go)
Requires:       go(github.com/anchore/stereoscope)
Requires:       go(github.com/anmitsu/go-shlex)
Requires:       go(github.com/aquasecurity/go-pep440-version)
Requires:       go(github.com/bitnami/go-version)
Requires:       go(github.com/blakesmith/ar)
Requires:       go(github.com/bmatcuk/doublestar/v4)
Requires:       go(github.com/cespare/xxhash/v2)
Requires:       go(github.com/charmbracelet/bubbles)
Requires:       go(github.com/charmbracelet/bubbletea)
Requires:       go(github.com/charmbracelet/lipgloss)
Requires:       go(github.com/deitch/magic)
Requires:       go(github.com/diskfs/go-diskfs)
Requires:       go(github.com/distribution/reference)
Requires:       go(github.com/dustin/go-humanize)
Requires:       go(github.com/elliotchance/phpserialize)
Requires:       go(github.com/facebookincubator/nvdtools)
Requires:       go(github.com/github/go-spdx/v2)
Requires:       go(github.com/go-git/go-billy/v5)
Requires:       go(github.com/go-git/go-git/v5)
Requires:       go(github.com/go-viper/mapstructure/v2)
Requires:       go(github.com/goccy/go-yaml)
Requires:       go(github.com/gohugoio/hashstructure)
Requires:       go(github.com/google/go-containerregistry)
Requires:       go(github.com/google/licensecheck)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/gookit/color)
Requires:       go(github.com/gpustack/gguf-parser-go)
Requires:       go(github.com/hashicorp/go-cleanhttp)
Requires:       go(github.com/hashicorp/go-getter)
Requires:       go(github.com/hashicorp/go-multierror)
Requires:       go(github.com/hashicorp/hcl/v2)
Requires:       go(github.com/iancoleman/strcase)
Requires:       go(github.com/invopop/jsonschema)
Requires:       go(github.com/jedib0t/go-pretty/v6)
Requires:       go(github.com/jinzhu/copier)
Requires:       go(github.com/kastenhq/goversion)
Requires:       go(github.com/magiconair/properties)
Requires:       go(github.com/mholt/archives)
Requires:       go(github.com/moby/sys/mountinfo)
Requires:       go(github.com/nix-community/go-nix)
Requires:       go(github.com/olekukonko/tablewriter) >= 1.0
Requires:       go(github.com/opencontainers/go-digest)
Requires:       go(github.com/pelletier/go-toml)
Requires:       go(github.com/rust-secure-code/go-rustaudit)
Requires:       go(github.com/saintfish/chardet)
Requires:       go(github.com/sassoftware/go-rpmutils)
Requires:       go(github.com/scylladb/go-set)
Requires:       go(github.com/sergi/go-diff)
Requires:       go(github.com/spdx/gordf)
Requires:       go(github.com/spdx/tools-golang)
Requires:       go(github.com/spf13/afero)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/ulikunitz/xz)
Requires:       go(github.com/vbatts/go-mtree)
Requires:       go(github.com/vifraa/gopom)
Requires:       go(github.com/wagoodman/go-partybus)
Requires:       go(github.com/wagoodman/go-progress)
Requires:       go(github.com/wk8/go-ordered-map/v2)
Requires:       go(github.com/xeipuuv/gojsonschema)
Requires:       go(github.com/zyedidia/generic)
Requires:       go(go.yaml.in/yaml/v3)
Requires:       go(golang.org/x/exp)
Requires:       go(golang.org/x/mod)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/time)
Requires:       go(gopkg.in/yaml.v3)
Requires:       go(modernc.org/sqlite)

%description -n go-github-anchore-syft
This package provides the reusable Go library source for
github.com/anchore/syft.

%prep -a
# Fix Go 1.27 encoding/json/v2 infinite recursion in Document.UnmarshalJSON (Alias must not be pointer type).
sed -i 's/type Alias \*Document/type Alias Document/; s/aux := Alias(d)/aux := (*Alias)(d)/' syft/format/syftjson/model/document.go
# Match openRuyi's invopop/jsonschema ordered-map type in comments_test.go.
sed -i 's|"github.com/wk8/go-ordered-map/v2"|"github.com/pb33f/ordered-map/v2"|' internal/jsonschema/comments_test.go
%go_prep

%build
%{go_common}
cd %{_builddir}/go/src/%{go_import_path}
%{__go} build -o %{_builddir}/%{_name} ./cmd/%{_name}

%install
install -D -m 0755 %{_builddir}/%{_name} %{buildroot}%{_bindir}/%{_name}
%buildsystem_golangmodules_install
# Remove binary test fixture from shipped noarch package while keeping it for %check.
rm -f %{buildroot}%{go_sys_gopath}/%{go_import_path}/cmd/syft/internal/test/integration/testdata/image-go-bin-arch-coverage/test

%check -p
# Several internal metadata/capability tests invoke `git rev-parse --show-toplevel` to locate repo root.
git -C %{_builddir}/go/src/%{go_import_path} init -q

%files
%doc README.md
%license LICENSE
%{_bindir}/%{_name}

%files -n go-github-anchore-syft
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
