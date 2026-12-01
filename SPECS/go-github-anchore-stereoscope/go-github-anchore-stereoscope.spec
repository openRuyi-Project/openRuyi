# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           stereoscope
%define go_import_path  github.com/anchore/stereoscope
# Exclude integration suite requiring docker, podman, containerd, singularity, and live oci-registry.
%define go_test_exclude %{go_import_path}/test/integration

Name:           go-github-anchore-stereoscope
Version:        0.1.22
Release:        %autorelease
Summary:        Go library for github.com/anchore/stereoscope
License:        Apache-2.0
URL:            https://github.com/anchore/stereoscope
#!RemoteAsset:  sha256:c1ae829c9e8694ecfbfc5249c74cf9f960375a9c897a37acd6f85df18ac87b3a
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# pkg/file/id_set_test.go triggers go vet %q format warning on file.ID;
# tar-cache fixture tests require docker CLI and Test_DockerMainRegistry_Provide queries live index.docker.io.
BuildOption(check):  -vet=off -skip '^TestFileMetadataFromTar$|^TestIndexedTarIndex_GoCase$|^TestMetadataFromTar$|^TestReaderFromTar_GoCase$|^TestReaderFromTar_MissingFile$|^TestFileCatalog_GetBasenames$|^TestFileCatalog_GetByBasename$|^TestFileCatalog_GetByBasenameGlob$|^TestFileCatalog_GetByExtension$|^TestFileCatalog_GetByMimeType$|^TestFileCatalog_Open$|^Test_DockerMainRegistry_Provide$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/containerd/log/otel)
BuildRequires:  go(github.com/GoogleCloudPlatform/docker-credential-gcr)
BuildRequires:  go(github.com/adrg/xdg)
BuildRequires:  go(github.com/anchore/go-collections)
BuildRequires:  go(github.com/anchore/go-homedir)
BuildRequires:  go(github.com/anchore/go-logger)
BuildRequires:  go(github.com/awslabs/amazon-ecr-credential-helper/ecr-login)
BuildRequires:  go(github.com/becheran/wildmatch-go)
BuildRequires:  go(github.com/bmatcuk/doublestar/v4)
BuildRequires:  go(github.com/containerd/containerd/v2)
BuildRequires:  go(github.com/containerd/errdefs)
BuildRequires:  go(github.com/containerd/platforms)
BuildRequires:  go(github.com/docker/cli/cli/config)
BuildRequires:  go(github.com/docker/cli/cli/connhelper)
BuildRequires:  go(github.com/docker/go-connections)
BuildRequires:  go(github.com/gabriel-vasile/mimetype)
BuildRequires:  go(github.com/gkampitakis/go-snaps)
BuildRequires:  go(github.com/go-test/deep)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/go-containerregistry)
BuildRequires:  go(github.com/moby/moby/client)
BuildRequires:  go(github.com/opencontainers/go-digest)
BuildRequires:  go(github.com/opencontainers/image-spec)
BuildRequires:  go(github.com/pelletier/go-toml)
BuildRequires:  go(github.com/scylladb/go-set)
BuildRequires:  go(github.com/spf13/afero)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/sylabs/sif/v2)
BuildRequires:  go(github.com/sylabs/squashfs)
BuildRequires:  go(github.com/wagoodman/go-partybus)
BuildRequires:  go(github.com/wagoodman/go-progress)
BuildRequires:  go(golang.org/x/crypto)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/GoogleCloudPlatform/docker-credential-gcr)
Requires:       go(github.com/adrg/xdg)
Requires:       go(github.com/anchore/go-collections)
Requires:       go(github.com/anchore/go-homedir)
Requires:       go(github.com/anchore/go-logger)
Requires:       go(github.com/awslabs/amazon-ecr-credential-helper/ecr-login)
Requires:       go(github.com/becheran/wildmatch-go)
Requires:       go(github.com/bmatcuk/doublestar/v4)
Requires:       go(github.com/containerd/containerd/v2)
Requires:       go(github.com/containerd/log/otel)
Requires:       go(github.com/containerd/errdefs)
Requires:       go(github.com/containerd/platforms)
Requires:       go(github.com/docker/cli/cli/config)
Requires:       go(github.com/docker/cli/cli/connhelper)
Requires:       go(github.com/docker/go-connections)
Requires:       go(github.com/gabriel-vasile/mimetype)
Requires:       go(github.com/google/go-containerregistry)
Requires:       go(github.com/moby/moby/client)
Requires:       go(github.com/opencontainers/go-digest)
Requires:       go(github.com/opencontainers/image-spec)
Requires:       go(github.com/pelletier/go-toml)
Requires:       go(github.com/scylladb/go-set)
Requires:       go(github.com/spf13/afero)
Requires:       go(github.com/sylabs/sif/v2)
Requires:       go(github.com/sylabs/squashfs)
Requires:       go(github.com/wagoodman/go-partybus)
Requires:       go(github.com/wagoodman/go-progress)
Requires:       go(golang.org/x/crypto)

%description
This package provides the Go library source for github.com/anchore/stereoscope.

%install -a
# Remove non-source Mach-O binary test fixture from shipped noarch package while keeping it for %check.
rm -f %{buildroot}%{go_sys_gopath}/%{go_import_path}/pkg/file/testdata/mime/mach-binary

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
