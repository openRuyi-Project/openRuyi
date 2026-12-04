# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name safe_arch
%global full_version 1.2.0
%global pkgname safe-arch-1

Name:           rust-safe-arch-1
Version:        1.2.0
Release:        %autorelease
Summary:        Safe wrappers for CPU intrinsics
License:        Zlib OR Apache-2.0 OR MIT
URL:            https://github.com/Lokathor/safe_arch
#!RemoteAsset:  sha256:42c6efa15875e6ecb39ca61fb0b0c1a40b84fac5a5ffe71eef7d1000c8eb3f5f
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
safe_arch provides safe wrappers for architecture-specific Rust intrinsics
selected by the CPU features enabled at compile time.

%package     -n %{name}+bytemuck
Summary:        Crate that exposes `core::arch` safely via `#[cfg()]` - feature "bytemuck"
Provides:       crate(%{pkgname}/bytemuck) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bytemuck-1/default) >= 1.24.0

%description -n %{name}+bytemuck
This package pulls in the dependencies for the "bytemuck" feature of the
safe_arch crate.

%files
%license LICENSE-APACHE.md
%license LICENSE-MIT.md
%license LICENSE-ZLIB.md
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
