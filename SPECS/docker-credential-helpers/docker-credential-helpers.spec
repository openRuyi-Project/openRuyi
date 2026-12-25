# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           docker-credential-helpers
%define go_import_path  github.com/docker/docker-credential-helpers

Name:           docker-credential-helpers
Version:        0.9.3
Release:        %autorelease
Summary:        Programs and Go library to keep Docker credentials safe in native keystores
License:        MIT
URL:            https://github.com/docker/docker-credential-helpers
#!RemoteAsset:  sha256:1111c403d50fc26bee310db8bed4fb7d98a43e88850e2ad47403e8f2e9109860
Source0:        https://github.com/docker/docker-credential-helpers/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golangmodules

# TestPassHelper requires an initialized pass/gpg store absent in buildroots.
BuildOption(check):  -skip '^TestPassHelper'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  pass
BuildRequires:  pkgconfig(libsecret-1)
BuildRequires:  go(github.com/danieljoos/wincred)

Requires:       pass

%description
docker-credential-helpers provides native credential store helper binaries
(docker-credential-pass and docker-credential-secretservice) for storing and
retrieving container registry credentials using the system password store or
Secret Service.

%package     -n go-github-docker-docker-credential-helpers
Summary:        Go library and client packages for docker-credential-helpers
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/danieljoos/wincred)

%description -n go-github-docker-docker-credential-helpers
This package provides the reusable Go client and credentials interface packages
from github.com/docker/docker-credential-helpers.

%prep -a
rm -rf vendor
%go_prep

%build -a
%go_common
export CGO_ENABLED=1
export CGO_CFLAGS="${CFLAGS} -Wno-atomic-alignment"
export GOFLAGS="-buildmode=pie -trimpath"
cd %{_builddir}/go/src/%{go_import_path}
for helper in pass secretservice; do
    %__go build %{go_build_flags_default} \
        -ldflags "-X %{go_import_path}/credentials.Version=v%{version} -X %{go_import_path}/credentials.Package=%{go_import_path} -X %{go_import_path}/credentials.Name=docker-credential-${helper}" \
        -o %{_builddir}/docker-credential-${helper} ./${helper}/cmd
done

%install -a
install -D -m 0755 %{_builddir}/docker-credential-pass %{buildroot}%{_bindir}/docker-credential-pass
install -D -m 0755 %{_builddir}/docker-credential-secretservice %{buildroot}%{_bindir}/docker-credential-secretservice

%check -p
%{buildroot}%{_bindir}/docker-credential-pass version
%{buildroot}%{_bindir}/docker-credential-secretservice version

%files
%doc README.md
%license LICENSE
%{_bindir}/docker-credential-pass
%{_bindir}/docker-credential-secretservice

%files -n go-github-docker-docker-credential-helpers
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
