# SPDX-FileCopyrightText: (C) 2025, 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025, 2026 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           patchelf
Version:        0.18.0
Release:        %autorelease
Summary:        A utility for patching ELF binaries
License:        GPL-3.0-or-later
URL:            https://nixos.org/patchelf.html
VCS:            git:https://github.com/NixOS/patchelf
#!RemoteAsset:  sha256:1451d01ee3a21100340aed867d0b799f46f0b1749680028d38c3f5d0128fb8a7
Source0:        https://github.com/NixOS/patchelf/archive/refs/tags/%{version}/patchelf-%{version}.tar.gz
BuildSystem:    autotools

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  pkgconfig(python3)

%description
PatchELF is a simple utility for modifying an existing ELF executable
or library. It can change the dynamic loader ("ELF interpreter")
of an executable and change the RPATH of an executable or library.

%package     -n python-%{name}
Summary:        Python package metadata for patchelf
Requires:       %{name} = %{version}-%{release}
Provides:       python3-patchelf = %{version}-%{release}
BuildArch:      noarch

%description -n python-patchelf
This package registers patchelf as installed Python package for the purpose
of using "patchelf" as a build dependency in a pyproject.toml file.

%prep -a
# package ships elf.h - delete to use glibc-headers one
%{__rm} -f src/elf.h

%conf -p
autoreconf -fiv

%install -p
# Create python package metadata
mkdir -p %{buildroot}%{python3_sitelib}/%{name}-%{version}.dist-info
echo "rpm" > %{buildroot}%{python3_sitelib}/%{name}-%{version}.dist-info/INSTALLER
cat > %{buildroot}%{python3_sitelib}/%{name}-%{version}.dist-info/METADATA <<_EOF
Metadata-Version: 2.1
Name: %{name}
Version: %{version}
_EOF

%check -p
# Mostly this is to avoid -Wl,-z,noexecstack break the functional tests.
sed -i 's/^LDFLAGS = .*$/LDFLAGS = -Wl,-z,relro,-z,now/' tests/Makefile

%files
%license COPYING
%doc README.md
%{_bindir}/patchelf
%{_mandir}/man1/patchelf.1*
%{_datadir}/zsh/site-functions/_patchelf

%files -n python-%{name}
%{python3_sitelib}/%{name}-%{version}.dist-info/

%changelog
%autochangelog
