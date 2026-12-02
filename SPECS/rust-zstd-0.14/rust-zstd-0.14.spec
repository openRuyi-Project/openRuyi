# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name zstd
%global full_version 0.14.5
%global pkgname zstd-0.14

Name:           rust-zstd-0.14
Version:        0.14.5
Release:        %autorelease
Summary:        Rust crate "zstd"
License:        BSD-3-Clause
URL:            https://github.com/gyscos/zstd-rs
#!RemoteAsset:  sha256:465cb081cac3a28a84ef547702dba1fe0f4a9f22e4e57a0b675ceee028c2af80
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(zstd-safe-8/std) >= 8.4.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/doc-cfg) = %{version}
Provides:       crate(%{pkgname}/wasm) = %{version}

%description
Source code for takopackized Rust crate "zstd"

%package     -n %{name}+arrays
Summary:        Binding for the zstd compression library - feature "arrays"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-safe-8/arrays) >= 8.4.0
Requires:       crate(zstd-safe-8/std) >= 8.4.0
Provides:       crate(%{pkgname}/arrays) = %{version}

%description -n %{name}+arrays
This metapackage enables feature "arrays" for the Rust zstd crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+bindgen
Summary:        Binding for the zstd compression library - feature "bindgen"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-safe-8/bindgen) >= 8.4.0
Requires:       crate(zstd-safe-8/std) >= 8.4.0
Provides:       crate(%{pkgname}/bindgen) = %{version}

%description -n %{name}+bindgen
This metapackage enables feature "bindgen" for the Rust zstd crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+cmake
Summary:        Binding for the zstd compression library - feature "cmake"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-safe-8/cmake) >= 8.4.0
Requires:       crate(zstd-safe-8/std) >= 8.4.0
Provides:       crate(%{pkgname}/cmake) = %{version}

%description -n %{name}+cmake
This metapackage enables feature "cmake" for the Rust zstd crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+debug
Summary:        Binding for the zstd compression library - feature "debug"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-safe-8/debug) >= 8.4.0
Requires:       crate(zstd-safe-8/std) >= 8.4.0
Provides:       crate(%{pkgname}/debug) = %{version}

%description -n %{name}+debug
This metapackage enables feature "debug" for the Rust zstd crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        Binding for the zstd compression library - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/arrays) = %{version}
Requires:       crate(%{pkgname}/legacy) = %{version}
Requires:       crate(%{pkgname}/zdict-builder) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust zstd crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+experimental
Summary:        Binding for the zstd compression library - feature "experimental"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-safe-8/experimental) >= 8.4.0
Requires:       crate(zstd-safe-8/std) >= 8.4.0
Provides:       crate(%{pkgname}/experimental) = %{version}

%description -n %{name}+experimental
This metapackage enables feature "experimental" for the Rust zstd crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+fat-lto
Summary:        Binding for the zstd compression library - feature "fat-lto"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-safe-8/fat-lto) >= 8.4.0
Requires:       crate(zstd-safe-8/std) >= 8.4.0
Provides:       crate(%{pkgname}/fat-lto) = %{version}

%description -n %{name}+fat-lto
This metapackage enables feature "fat-lto" for the Rust zstd crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+legacy
Summary:        Binding for the zstd compression library - feature "legacy"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-safe-8/legacy) >= 8.4.0
Requires:       crate(zstd-safe-8/std) >= 8.4.0
Provides:       crate(%{pkgname}/legacy) = %{version}

%description -n %{name}+legacy
This metapackage enables feature "legacy" for the Rust zstd crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+no-asm
Summary:        Binding for the zstd compression library - feature "no_asm"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-safe-8/no-asm) >= 8.4.0
Requires:       crate(zstd-safe-8/std) >= 8.4.0
Provides:       crate(%{pkgname}/no-asm) = %{version}

%description -n %{name}+no-asm
This metapackage enables feature "no_asm" for the Rust zstd crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+pkg-config
Summary:        Binding for the zstd compression library - feature "pkg-config"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-safe-8/pkg-config) >= 8.4.0
Requires:       crate(zstd-safe-8/std) >= 8.4.0
Provides:       crate(%{pkgname}/pkg-config) = %{version}

%description -n %{name}+pkg-config
This metapackage enables feature "pkg-config" for the Rust zstd crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rust-backend
Summary:        Binding for the zstd compression library - feature "rust-backend"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-safe-8/rust-backend) >= 8.4.0
Requires:       crate(zstd-safe-8/std) >= 8.4.0
Provides:       crate(%{pkgname}/rust-backend) = %{version}

%description -n %{name}+rust-backend
This metapackage enables feature "rust-backend" for the Rust zstd crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+thin
Summary:        Binding for the zstd compression library - feature "thin"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-safe-8/std) >= 8.4.0
Requires:       crate(zstd-safe-8/thin) >= 8.4.0
Provides:       crate(%{pkgname}/thin) = %{version}

%description -n %{name}+thin
This metapackage enables feature "thin" for the Rust zstd crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+thin-lto
Summary:        Binding for the zstd compression library - feature "thin-lto"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-safe-8/std) >= 8.4.0
Requires:       crate(zstd-safe-8/thin-lto) >= 8.4.0
Provides:       crate(%{pkgname}/thin-lto) = %{version}

%description -n %{name}+thin-lto
This metapackage enables feature "thin-lto" for the Rust zstd crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+vendored
Summary:        Binding for the zstd compression library - feature "vendored"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-safe-8/std) >= 8.4.0
Requires:       crate(zstd-safe-8/vendored) >= 8.4.0
Provides:       crate(%{pkgname}/vendored) = %{version}

%description -n %{name}+vendored
This metapackage enables feature "vendored" for the Rust zstd crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+with-rust-allocator
Summary:        Binding for the zstd compression library - feature "with-rust-allocator"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-safe-8/std) >= 8.4.0
Requires:       crate(zstd-safe-8/with-rust-allocator) >= 8.4.0
Provides:       crate(%{pkgname}/with-rust-allocator) = %{version}

%description -n %{name}+with-rust-allocator
This metapackage enables feature "with-rust-allocator" for the Rust zstd crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zdict-builder
Summary:        Binding for the zstd compression library - feature "zdict_builder"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-safe-8/std) >= 8.4.0
Requires:       crate(zstd-safe-8/zdict-builder) >= 8.4.0
Provides:       crate(%{pkgname}/zdict-builder) = %{version}

%description -n %{name}+zdict-builder
This metapackage enables feature "zdict_builder" for the Rust zstd crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zstdmt
Summary:        Binding for the zstd compression library - feature "zstdmt"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-safe-8/std) >= 8.4.0
Requires:       crate(zstd-safe-8/zstdmt) >= 8.4.0
Provides:       crate(%{pkgname}/zstdmt) = %{version}

%description -n %{name}+zstdmt
This metapackage enables feature "zstdmt" for the Rust zstd crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
