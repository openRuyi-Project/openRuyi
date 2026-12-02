# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name zstd-sys
%global full_version 2.2.0+zstd.1.6.0
%global pkgname zstd-sys-2

Name:           rust-zstd-sys-2
Version:        2.2.0
Release:        %autorelease
Summary:        Rust crate "zstd-sys"
License:        BSD-3-Clause AND BSD-2-Clause
URL:            https://github.com/gyscos/zstd-rs
#!RemoteAsset:  sha256:c3f4089cda6dda4dc43c43dd9f8964140064fd2f752f3da46c3a483c3c175160
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(cc-1) >= 1.0.45
Requires:       crate(cc-1/parallel) >= 1.0.45
Requires:       crate(pkg-config-0.3) >= 0.3.28

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/debug) = %{version}
Provides:       crate(%{pkgname}/experimental) = %{version}
Provides:       crate(%{pkgname}/fat-lto) = %{version}
Provides:       crate(%{pkgname}/legacy) = %{version}
Provides:       crate(%{pkgname}/no-asm) = %{version}
Provides:       crate(%{pkgname}/no-wasm-shim) = %{version}
Provides:       crate(%{pkgname}/non-cargo) = %{version}
Provides:       crate(%{pkgname}/pkg-config) = %{version}
Provides:       crate(%{pkgname}/seekable) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}
Provides:       crate(%{pkgname}/thin) = %{version}
Provides:       crate(%{pkgname}/thin-lto) = %{version}
Provides:       crate(%{pkgname}/vendored) = %{version}
Provides:       crate(%{pkgname}/zdict-builder) = %{version}
Provides:       crate(%{pkgname}/zstdmt) = %{version}

%description
Source code for takopackized Rust crate "zstd-sys"

%package     -n %{name}+bindgen
Summary:        Low-level bindings for the zstd compression library - feature "bindgen"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bindgen-0.73/runtime) >= 0.73.2
Provides:       crate(%{pkgname}/bindgen) = %{version}

%description -n %{name}+bindgen
This metapackage enables feature "bindgen" for the Rust zstd-sys crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+cmake
Summary:        Low-level bindings for the zstd compression library - feature "cmake"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(cmake-0.1/default) >= 0.1.0
Provides:       crate(%{pkgname}/cmake) = %{version}

%description -n %{name}+cmake
This metapackage enables feature "cmake" for the Rust zstd-sys crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        Low-level bindings for the zstd compression library - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/legacy) = %{version}
Requires:       crate(%{pkgname}/zdict-builder) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust zstd-sys crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rust-backend
Summary:        Low-level bindings for the zstd compression library - feature "rust-backend"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(libzstd-rs-sys-0.0.1-prerelease.2/default) >= 0.0.1-prerelease.2
Requires:       crate(libzstd-rs-sys-0.0.1-prerelease.2/export-symbols) >= 0.0.1-prerelease.2
Provides:       crate(%{pkgname}/rust-backend) = %{version}

%description -n %{name}+rust-backend
This metapackage enables feature "rust-backend" for the Rust zstd-sys crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
