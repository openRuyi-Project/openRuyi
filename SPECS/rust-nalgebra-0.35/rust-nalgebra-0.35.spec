# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name nalgebra
%global full_version 0.35.0
%global pkgname nalgebra-0.35

Name:           rust-nalgebra-0.35
Version:        0.35.0
Release:        %autorelease
Summary:        Linear algebra library for Rust
License:        Apache-2.0
URL:            https://nalgebra.rs
VCS:            git:https://github.com/dimforge/nalgebra.git
#!RemoteAsset:  sha256:adc43a60c217b0c6ff46e47f26911015ad8d2e5a8be1af668c67e370d99a4346
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

# Omit optional integrations without packaged dependencies.
Patch2001:      2001-disable-unavailable-features.patch

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/alloc) = %{version}
Provides:       crate(%{pkgname}/slow-tests) = %{version}
Provides:       crate(%{pkgname}/sparse) = %{version}

Requires:       crate(approx-0.5) >= 0.5.0
Requires:       crate(num-complex-0.4) >= 0.4.0
Requires:       crate(num-rational-0.4) >= 0.4.0
Requires:       crate(num-traits-0.2) >= 0.2.0
Requires:       crate(simba-0.10) >= 0.10.0
Requires:       crate(typenum-1/default) >= 1.12.0

%description
nalgebra provides vectors and matrices with static or dynamic dimensions,
as well as types for geometric transformations.

%package     -n %{name}+bytemuck
Summary:        Rust nalgebra feature "bytemuck"
Provides:       crate(%{pkgname}/bytemuck) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bytemuck-1/default) >= 1.5.0

%description -n %{name}+bytemuck
This package pulls in the dependencies for the "bytemuck" feature of the
nalgebra crate.

%package     -n %{name}+convert-bytemuck
Summary:        Rust nalgebra feature "convert-bytemuck"
Provides:       crate(%{pkgname}/convert-bytemuck) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/bytemuck) = %{version}
Requires:       crate(num-complex-0.4/bytemuck) >= 0.4.0

%description -n %{name}+convert-bytemuck
This package pulls in the dependencies for the "convert-bytemuck" feature
of the nalgebra crate.

%package     -n %{name}+debug
Summary:        Rust nalgebra feature "debug"
Provides:       crate(%{pkgname}/debug) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/rand) = %{version}
Requires:       crate(approx-0.5/num-complex) >= 0.5.0

%description -n %{name}+debug
This package pulls in the dependencies for the "debug" feature of the
nalgebra crate.

%package     -n %{name}+default
Summary:        Rust nalgebra feature "default"
Provides:       crate(%{pkgname}/default) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/macros) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+default
This package pulls in the dependencies for the "default" feature of the
nalgebra crate.

%package     -n %{name}+defmt
Summary:        Rust nalgebra feature "defmt"
Provides:       crate(%{pkgname}/defmt) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(defmt-1/default) >= 1.0.1

%description -n %{name}+defmt
This package pulls in the dependencies for the "defmt" feature of the
nalgebra crate.

%package     -n %{name}+glam030
Summary:        Rust nalgebra feature "glam030" and 1 more
Provides:       crate(%{pkgname}/convert-glam030) = %{version}
Provides:       crate(%{pkgname}/glam030) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(glam-0.30) >= 0.30.0

%description -n %{name}+glam030
This package pulls in the dependencies for the "glam030" feature of the
nalgebra crate.

It also provides the "convert-glam030" feature.

%package     -n %{name}+glam031
Summary:        Rust nalgebra feature "glam031" and 1 more
Provides:       crate(%{pkgname}/convert-glam031) = %{version}
Provides:       crate(%{pkgname}/glam031) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(glam-0.31) >= 0.31.0

%description -n %{name}+glam031
This package pulls in the dependencies for the "glam031" feature of the
nalgebra crate.

It also provides the "convert-glam031" feature.

%package     -n %{name}+glam032
Summary:        Rust nalgebra feature "glam032" and 1 more
Provides:       crate(%{pkgname}/convert-glam032) = %{version}
Provides:       crate(%{pkgname}/glam032) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(glam-0.32) >= 0.32.0

%description -n %{name}+glam032
This package pulls in the dependencies for the "glam032" feature of the
nalgebra crate.

It also provides the "convert-glam032" feature.

%package     -n %{name}+glam033
Summary:        Rust nalgebra feature "glam033" and 1 more
Provides:       crate(%{pkgname}/convert-glam033) = %{version}
Provides:       crate(%{pkgname}/glam033) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(glam-0.33/f64) >= 0.33.0
Requires:       crate(glam-0.33/i32) >= 0.33.0
Requires:       crate(glam-0.33/u32) >= 0.33.0

%description -n %{name}+glam033
This package pulls in the dependencies for the "glam033" feature of the
nalgebra crate.

It also provides the "convert-glam033" feature.

%package     -n %{name}+io
Summary:        Rust nalgebra feature "io"
Provides:       crate(%{pkgname}/io) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/pest) = %{version}
Requires:       crate(%{pkgname}/pest-derive) = %{version}

%description -n %{name}+io
This package pulls in the dependencies for the "io" feature of the nalgebra
crate.

%package     -n %{name}+libm
Summary:        Rust nalgebra feature "libm"
Provides:       crate(%{pkgname}/libm) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(glam-0.30/libm) >= 0.30.0
Requires:       crate(glam-0.31/libm) >= 0.31.0
Requires:       crate(glam-0.32/libm) >= 0.32.0
Requires:       crate(glam-0.33/f64) >= 0.33.0
Requires:       crate(glam-0.33/i32) >= 0.33.0
Requires:       crate(glam-0.33/libm) >= 0.33.0
Requires:       crate(glam-0.33/u32) >= 0.33.0
Requires:       crate(simba-0.10/libm) >= 0.10.0

%description -n %{name}+libm
This package pulls in the dependencies for the "libm" feature of the
nalgebra crate.

%package     -n %{name}+libm-force
Summary:        Rust nalgebra feature "libm-force"
Provides:       crate(%{pkgname}/libm-force) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(simba-0.10/libm-force) >= 0.10.0

%description -n %{name}+libm-force
This package pulls in the dependencies for the "libm-force" feature of the
nalgebra crate.

%package     -n %{name}+matrixmultiply
Summary:        Rust nalgebra feature "matrixmultiply"
Provides:       crate(%{pkgname}/matrixmultiply) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(matrixmultiply-0.3/default) >= 0.3.0

%description -n %{name}+matrixmultiply
This package pulls in the dependencies for the "matrixmultiply" feature of
the nalgebra crate.

%package     -n %{name}+mint
Summary:        Rust nalgebra feature "mint" and 1 more
Provides:       crate(%{pkgname}/convert-mint) = %{version}
Provides:       crate(%{pkgname}/mint) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(mint-0.5/default) >= 0.5.0

%description -n %{name}+mint
This package pulls in the dependencies for the "mint" feature of the
nalgebra crate.

It also provides the "convert-mint" feature.

%package     -n %{name}+nalgebra-macros
Summary:        Rust nalgebra feature "nalgebra-macros" and 1 more
Provides:       crate(%{pkgname}/macros) = %{version}
Provides:       crate(%{pkgname}/nalgebra-macros) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(nalgebra-macros-0.3/default) >= 0.3.0

%description -n %{name}+nalgebra-macros
This package pulls in the dependencies for the "nalgebra-macros" feature of
the nalgebra crate.

It also provides the "macros" feature.

%package     -n %{name}+pest
Summary:        Rust nalgebra feature "pest"
Provides:       crate(%{pkgname}/pest) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(pest-2/default) >= 2.0.0

%description -n %{name}+pest
This package pulls in the dependencies for the "pest" feature of the
nalgebra crate.

%package     -n %{name}+pest-derive
Summary:        Rust nalgebra feature "pest_derive"
Provides:       crate(%{pkgname}/pest-derive) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(pest-derive-2/default) >= 2.0.0

%description -n %{name}+pest-derive
This package pulls in the dependencies for the "pest_derive" feature of the
nalgebra crate.

%package     -n %{name}+proptest
Summary:        Rust nalgebra feature "proptest" and 1 more
Provides:       crate(%{pkgname}/proptest) = %{version}
Provides:       crate(%{pkgname}/proptest-support) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(proptest-1/std) >= 1.0.0

%description -n %{name}+proptest
This package pulls in the dependencies for the "proptest" feature of the
nalgebra crate.

It also provides the "proptest-support" feature.

%package     -n %{name}+quickcheck
Summary:        Rust nalgebra feature "quickcheck" and 1 more
Provides:       crate(%{pkgname}/arbitrary) = %{version}
Provides:       crate(%{pkgname}/quickcheck) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(quickcheck-1/default) >= 1.0.0

%description -n %{name}+quickcheck
This package pulls in the dependencies for the "quickcheck" feature of the
nalgebra crate.

It also provides the "arbitrary" feature.

%package     -n %{name}+rand
Summary:        Rust nalgebra feature "rand"
Provides:       crate(%{pkgname}/rand) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/rand-distr) = %{version}
Requires:       crate(%{pkgname}/rand-no-std) = %{version}
Requires:       crate(rand-0.10/std) >= 0.10.0
Requires:       crate(rand-0.10/std-rng) >= 0.10.0
Requires:       crate(rand-0.10/thread-rng) >= 0.10.0

%description -n %{name}+rand
This package pulls in the dependencies for the "rand" feature of the
nalgebra crate.

%package     -n %{name}+rand-package
Summary:        Rust nalgebra feature "rand-package" and 1 more
Provides:       crate(%{pkgname}/rand-no-std) = %{version}
Provides:       crate(%{pkgname}/rand-package) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rand-0.10) >= 0.10.0

%description -n %{name}+rand-package
This package pulls in the dependencies for the "rand-package" feature of
the nalgebra crate.

It also provides the "rand-no-std" feature.

%package     -n %{name}+rand-distr
Summary:        Rust nalgebra feature "rand_distr"
Provides:       crate(%{pkgname}/rand-distr) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rand-distr-0.6) >= 0.6.0

%description -n %{name}+rand-distr
This package pulls in the dependencies for the "rand_distr" feature of the
nalgebra crate.

%package     -n %{name}+rayon
Summary:        Rust nalgebra feature "rayon"
Provides:       crate(%{pkgname}/rayon) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rayon-1/default) >= 1.6.0

%description -n %{name}+rayon
This package pulls in the dependencies for the "rayon" feature of the
nalgebra crate.

%package     -n %{name}+rkyv
Summary:        Rust nalgebra feature "rkyv"
Provides:       crate(%{pkgname}/rkyv) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rkyv-0.7) >= 0.7.41

%description -n %{name}+rkyv
This package pulls in the dependencies for the "rkyv" feature of the
nalgebra crate.

%package     -n %{name}+rkyv-safe-deser
Summary:        Rust nalgebra feature "rkyv-safe-deser"
Provides:       crate(%{pkgname}/rkyv-safe-deser) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/rkyv-serialize) = %{version}
Requires:       crate(rkyv-0.7/validation) >= 0.7.41

%description -n %{name}+rkyv-safe-deser
This package pulls in the dependencies for the "rkyv-safe-deser" feature of
the nalgebra crate.

%package     -n %{name}+rkyv-serialize
Summary:        Rust nalgebra feature "rkyv-serialize"
Provides:       crate(%{pkgname}/rkyv-serialize) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/rkyv-serialize-no-std) = %{version}
Requires:       crate(rkyv-0.7/std) >= 0.7.41
Requires:       crate(rkyv-0.7/validation) >= 0.7.41

%description -n %{name}+rkyv-serialize
This package pulls in the dependencies for the "rkyv-serialize" feature of
the nalgebra crate.

%package     -n %{name}+rkyv-serialize-no-std
Summary:        Rust nalgebra feature "rkyv-serialize-no-std"
Provides:       crate(%{pkgname}/rkyv-serialize-no-std) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rkyv-0.7/size-32) >= 0.7.41

%description -n %{name}+rkyv-serialize-no-std
This package pulls in the dependencies for the "rkyv-serialize-no-std"
feature of the nalgebra crate.

%package     -n %{name}+serde
Summary:        Rust nalgebra feature "serde"
Provides:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/derive) >= 1.0.0

%description -n %{name}+serde
This package pulls in the dependencies for the "serde" feature of the
nalgebra crate.

%package     -n %{name}+serde-serialize
Summary:        Rust nalgebra feature "serde-serialize"
Provides:       crate(%{pkgname}/serde-serialize) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/serde-serialize-no-std) = %{version}
Requires:       crate(serde-1/derive) >= 1.0.0
Requires:       crate(serde-1/std) >= 1.0.0

%description -n %{name}+serde-serialize
This package pulls in the dependencies for the "serde-serialize" feature of
the nalgebra crate.

%package     -n %{name}+serde-serialize-no-std
Summary:        Rust nalgebra feature "serde-serialize-no-std"
Provides:       crate(%{pkgname}/serde-serialize-no-std) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(num-complex-0.4/serde) >= 0.4.0

%description -n %{name}+serde-serialize-no-std
This package pulls in the dependencies for the "serde-serialize-no-std"
feature of the nalgebra crate.

%package     -n %{name}+std
Summary:        Rust nalgebra feature "std"
Provides:       crate(%{pkgname}/std) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/matrixmultiply) = %{version}
Requires:       crate(approx-0.5/std) >= 0.5.0
Requires:       crate(glam-0.30/std) >= 0.30.0
Requires:       crate(glam-0.31/std) >= 0.31.0
Requires:       crate(glam-0.32/std) >= 0.32.0
Requires:       crate(glam-0.33/f64) >= 0.33.0
Requires:       crate(glam-0.33/i32) >= 0.33.0
Requires:       crate(glam-0.33/std) >= 0.33.0
Requires:       crate(glam-0.33/u32) >= 0.33.0
Requires:       crate(num-complex-0.4/std) >= 0.4.0
Requires:       crate(num-rational-0.4/std) >= 0.4.0
Requires:       crate(num-traits-0.2/std) >= 0.2.0
Requires:       crate(simba-0.10/std) >= 0.10.0

%description -n %{name}+std
This package pulls in the dependencies for the "std" feature of the
nalgebra crate.

%prep -a
find src -type f -name '*.rs' -perm /111 -exec chmod a-x {} +

%files
%license LICENSE
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
