# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name wide
%global full_version 1.7.1
%global pkgname wide-1

Name:           rust-wide-1
Version:        1.7.1
Release:        %autorelease
Summary:        Portable SIMD vector types
License:        (Zlib OR Apache-2.0 OR MIT) AND BSL-1.0
URL:            https://github.com/Lokathor/wide
#!RemoteAsset:  sha256:d920ac99c3c8edce110cb8d07dbb324d6d026011dce85b1e9355b70f0adacc4f
Source0:        https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
# The cube-root implementation uses coefficients from SLEEF.
#!RemoteAsset:  sha256:c9bff75738922193e67fa726fa225535870d2aa1059f91452c411736284ad566
Source1:        https://raw.githubusercontent.com/shibatch/sleef/906ca7512ee483296780a81a21b9ca715d40dfe1/LICENSE.txt#/LICENSE-BSL-1.0.txt
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

Requires:       crate(bytemuck-1/default) >= 1.24.0
Requires:       crate(safe-arch-1/bytemuck) >= 1.2.0
Requires:       crate(safe-arch-1/default) >= 1.2.0

%description
wide provides vector types and arithmetic operations that use SIMD
instructions when available and a portable fallback otherwise.

%package     -n %{name}+serde
Summary:        Rust wide feature "serde"
Provides:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-core-1) >= 1.0.0

%description -n %{name}+serde
This package pulls in the dependencies for the "serde" feature of the wide
crate.

%prep -a
install -pm 0644 %{SOURCE1} LICENSE-BSL-1.0.txt

%files
%license LICENSE-BSL-1.0.txt
%license LICENSE-APACHE.txt
%license LICENSE-MIT.txt
%license LICENSE-ZLIB.txt
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
