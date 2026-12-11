# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           mkuimage
%define go_import_path  github.com/u-root/mkuimage
%define commit_id 9a40452f5d3ba67f236a83de54fa2c40f797b68b

Name:           mkuimage
Version:        0+git20250905.9a40452
Release:        %autorelease
Summary:        Build initramfs images from Go commands
License:        BSD-3-Clause
URL:            https://github.com/u-root/mkuimage
#!RemoteAsset:  sha256:28645a42189b99df6431b46b5ec416b7abedebb8a79966e84ca0ee617af9c4de
Source0:        https://github.com/u-root/mkuimage/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
# Build the initramfs test commands from the same upstream u-root source that
# this dependency set packages, without creating a test-only RPM build cycle.
#!RemoteAsset:  sha256:161da1394da9acd96f69957620db630ce086f71bef62785bad4a82884eee9b77
Source1:        https://github.com/u-root/u-root/archive/v0.16.0.tar.gz#/u-root-0.16.0.tar.gz
BuildSystem:    golang

# The suite repeatedly cross-compiles complete initramfs images on RISC-V.
BuildOption(check):  -timeout=45m

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/hugelgupf/go-shlex)
BuildRequires:  go(github.com/u-root/gobusybox/src)
BuildRequires:  go(github.com/u-root/uio)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(gopkg.in/yaml.v3)

Requires:       go
Requires:       glibc

%description
Mkuimage builds initramfs images from files, commands and configurable
boot image definitions.

%package     -n go-github-u-root-mkuimage
Summary:        Go source for mkuimage
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/dustin/go-humanize)
Requires:       go(github.com/hugelgupf/go-shlex)
Requires:       go(github.com/u-root/gobusybox/src)
Requires:       go(github.com/u-root/uio)
Requires:       go(golang.org/x/exp)
Requires:       go(golang.org/x/sys)
Requires:       go(gopkg.in/yaml.v3)

%description -n go-github-u-root-mkuimage
Mkuimage builds initramfs images from files, commands and configurable
boot image definitions.

%build
%go_common
export GOTOOLCHAIN=local
install -d %{_builddir}/image-tools-bin
go build -v -buildmode=pie -trimpath -o %{_builddir}/image-tools-bin/gentpldeps %{go_import_path}/cmd/gentpldeps
go build -v -buildmode=pie -trimpath -o %{_builddir}/image-tools-bin/mkuimage %{go_import_path}/cmd/mkuimage

%install
install -d %{buildroot}%{_bindir}
install -m 0755 %{_builddir}/image-tools-bin/* %{buildroot}%{_bindir}/
%buildsystem_golangmodules_install

%check -p
%{buildroot}%{_bindir}/gentpldeps -h
%{buildroot}%{_bindir}/mkuimage -h
mkdir -p %{_builddir}/go/src/github.com/u-root/u-root
tar -xf %{SOURCE1} --strip-components=1 \
    -C %{_builddir}/go/src/github.com/u-root/u-root

%files
%doc README.md
%license LICENSE
%{_bindir}/gentpldeps
%{_bindir}/mkuimage

%files -n go-github-u-root-mkuimage
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
