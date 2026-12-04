# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name glam
%global full_version 0.33.12
%global pkgname glam-0.33

Name:           rust-glam-0.33
Version:        0.33.12
Release:        %autorelease
Summary:        3D math library for games and graphics
License:        MIT OR Apache-2.0
URL:            https://github.com/bitshifter/glam-rs
#!RemoteAsset:  sha256:37bfe73dc8ec21f54d181e5a60554327ec3f1c600c455a75ccbfc65d2106a6c4
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

# Omit optional integrations without packaged dependencies.
Patch2001:      2001-disable-unavailable-features.patch

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/cuda) = %{version}
Provides:       crate(%{pkgname}/debug-glam-assert) = %{version}
Provides:       crate(%{pkgname}/f64) = %{version}
Provides:       crate(%{pkgname}/fast-math) = %{version}
Provides:       crate(%{pkgname}/float-types) = %{version}
Provides:       crate(%{pkgname}/glam-assert) = %{version}
Provides:       crate(%{pkgname}/i16) = %{version}
Provides:       crate(%{pkgname}/i32) = %{version}
Provides:       crate(%{pkgname}/i64) = %{version}
Provides:       crate(%{pkgname}/i8) = %{version}
Provides:       crate(%{pkgname}/isize) = %{version}
Provides:       crate(%{pkgname}/scalar-math) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}
Provides:       crate(%{pkgname}/u16) = %{version}
Provides:       crate(%{pkgname}/u32) = %{version}
Provides:       crate(%{pkgname}/u64) = %{version}
Provides:       crate(%{pkgname}/u8) = %{version}
Provides:       crate(%{pkgname}/usize) = %{version}

%description
glam provides vectors, matrices, quaternions, and affine transformations
for game and graphics applications.

%package     -n %{name}+all-types
Summary:        Simple and fast 3D math library for games and graphics - feature "all-types"
Provides:       crate(%{pkgname}/all-types) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/float-types) = %{version}
Requires:       crate(%{pkgname}/integer-types) = %{version}
Requires:       crate(%{pkgname}/size-types) = %{version}

%description -n %{name}+all-types
This package pulls in the dependencies for the "all-types" feature of the
glam crate.

%package     -n %{name}+approx-05
Summary:        Rust glam feature "approx-05" and 1 more
Provides:       crate(%{pkgname}/approx) = %{version}
Provides:       crate(%{pkgname}/approx-05) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(approx-0.5) >= 0.5.0

%description -n %{name}+approx-05
This package pulls in the dependencies for the "approx-05" feature of the
glam crate.

It also provides the "approx" feature.

%package     -n %{name}+arbitrary
Summary:        Simple and fast 3D math library for games and graphics - feature "arbitrary"
Provides:       crate(%{pkgname}/arbitrary) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(arbitrary-1) >= 1.0.0

%description -n %{name}+arbitrary
This package pulls in the dependencies for the "arbitrary" feature of the
glam crate.

%package     -n %{name}+bytecheck
Summary:        Simple and fast 3D math library for games and graphics - feature "bytecheck"
Provides:       crate(%{pkgname}/bytecheck) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rkyv-0.8/bytecheck) >= 0.8.0

%description -n %{name}+bytecheck
This package pulls in the dependencies for the "bytecheck" feature of the
glam crate.

%package     -n %{name}+bytemuck
Summary:        Simple and fast 3D math library for games and graphics - feature "bytemuck"
Provides:       crate(%{pkgname}/bytemuck) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bytemuck-1/aarch64-simd) >= 1.9.0
Requires:       crate(bytemuck-1/derive) >= 1.9.0
Requires:       crate(bytemuck-1/wasm-simd) >= 1.9.0

%description -n %{name}+bytemuck
This package pulls in the dependencies for the "bytemuck" feature of the
glam crate.

%package     -n %{name}+core-simd
Summary:        Simple and fast 3D math library for games and graphics - feature "core-simd"
Provides:       crate(%{pkgname}/core-simd) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bytemuck-1/aarch64-simd) >= 1.9.0
Requires:       crate(bytemuck-1/derive) >= 1.9.0
Requires:       crate(bytemuck-1/nightly-portable-simd) >= 1.9.0
Requires:       crate(bytemuck-1/wasm-simd) >= 1.9.0

%description -n %{name}+core-simd
This package pulls in the dependencies for the "core-simd" feature of the
glam crate.

%package     -n %{name}+default
Summary:        Simple and fast 3D math library for games and graphics - feature "default"
Provides:       crate(%{pkgname}/default) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/all-types) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+default
This package pulls in the dependencies for the "default" feature of the
glam crate.

%package     -n %{name}+integer-types
Summary:        Rust glam feature "integer-types"
Provides:       crate(%{pkgname}/integer-types) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/i16) = %{version}
Requires:       crate(%{pkgname}/i32) = %{version}
Requires:       crate(%{pkgname}/i64) = %{version}
Requires:       crate(%{pkgname}/i8) = %{version}
Requires:       crate(%{pkgname}/u16) = %{version}
Requires:       crate(%{pkgname}/u32) = %{version}
Requires:       crate(%{pkgname}/u64) = %{version}
Requires:       crate(%{pkgname}/u8) = %{version}

%description -n %{name}+integer-types
This package pulls in the dependencies for the "integer-types" feature of
the glam crate.

%package     -n %{name}+libm
Summary:        Rust glam feature "libm" and 1 more
Provides:       crate(%{pkgname}/libm) = %{version}
Provides:       crate(%{pkgname}/nostd-libm) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(libm-0.2) >= 0.2.0

%description -n %{name}+libm
This package pulls in the dependencies for the "libm" feature of the glam
crate.

It also provides the "nostd-libm" feature.

%package     -n %{name}+mint-05
Summary:        Rust glam feature "mint-05" and 1 more
Provides:       crate(%{pkgname}/mint) = %{version}
Provides:       crate(%{pkgname}/mint-05) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(mint-0.5) >= 0.5.0

%description -n %{name}+mint-05
This package pulls in the dependencies for the "mint-05" feature of the
glam crate.

It also provides the "mint" feature.

%package     -n %{name}+rand-010
Summary:        Rust glam feature "rand-010" and 1 more
Provides:       crate(%{pkgname}/rand) = %{version}
Provides:       crate(%{pkgname}/rand-010) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rand-0.10) >= 0.10.0

%description -n %{name}+rand-010
This package pulls in the dependencies for the "rand-010" feature of the
glam crate.

It also provides the "rand" feature.

%package     -n %{name}+rkyv
Summary:        Rust glam feature "rkyv" and 1 more
Provides:       crate(%{pkgname}/rkyv) = %{version}
Provides:       crate(%{pkgname}/rkyv-08) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rkyv-0.8) >= 0.8.0

%description -n %{name}+rkyv
This package pulls in the dependencies for the "rkyv" feature of the glam
crate.

It also provides the "rkyv-08" feature.

%package     -n %{name}+serde
Summary:        Simple and fast 3D math library for games and graphics - feature "serde"
Provides:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-core-1) >= 1.0.0

%description -n %{name}+serde
This package pulls in the dependencies for the "serde" feature of the glam
crate.

%package     -n %{name}+size-types
Summary:        Simple and fast 3D math library for games and graphics - feature "size-types"
Provides:       crate(%{pkgname}/size-types) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/isize) = %{version}
Requires:       crate(%{pkgname}/usize) = %{version}

%description -n %{name}+size-types
This package pulls in the dependencies for the "size-types" feature of the
glam crate.

%package     -n %{name}+zerocopy-08
Summary:        Rust glam feature "zerocopy-08" and 1 more
Provides:       crate(%{pkgname}/zerocopy) = %{version}
Provides:       crate(%{pkgname}/zerocopy-08) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zerocopy-0.8/simd) >= 0.8.0
Requires:       crate(zerocopy-derive-0.8) >= 0.8.0

%description -n %{name}+zerocopy-08
This package pulls in the dependencies for the "zerocopy-08" feature of the
glam crate.

It also provides the "zerocopy" feature.

%files
%license LICENSE-APACHE
%license LICENSE-MIT
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
