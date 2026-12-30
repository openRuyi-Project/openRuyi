# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global commit e9d340b13a7bd35196256cf99a9409f5d621895b
%global shortcommit e9d340b
%global llvm_maj_ver 23
# Matches cmake/rs_bindings_from_cc/hashes.cmake for LLVM 23.
%global llvm_dev_date 20260714

Name:           crubit
Version:        0+git20261229.%{shortcommit}
Release:        %autorelease
Summary:        C++ and Rust bidirectional interoperability bindings generator
License:        Apache-2.0 WITH LLVM-exception AND Unicode-DFS-2015
URL:            https://crubit.rs
VCS:            git:https://github.com/google/crubit.git
#!RemoteAsset:  sha256:3843c6b18448610e7061f26a5d9dba43dfd25441e57c4466beff66a846144012
Source:         https://github.com/google/crubit/archive/%{commit}/%{name}-%{version}.tar.gz
BuildSystem:    rust

# Limit workspace members to the three CLI binaries and use object 0.37.
Patch2000:      2000-cargo-workspace-offline-packaging.patch

BuildOption(prep):  -n crubit-%{commit}
BuildOption(build):  -p rs_bindings_from_cc
%ifnarch x86_64
# test_subcommand_with_proc_macro hardcodes --target x86_64-unknown-linux-gnu.
BuildOption(check):  --skip test_subcommand_with_proc_macro
%endif

BuildRequires:  clang%{llvm_maj_ver}
BuildRequires:  clang%{llvm_maj_ver}-devel
BuildRequires:  gcc-c++
BuildRequires:  llvm%{llvm_maj_ver}-devel
BuildRequires:  rust
BuildRequires:  rust-rpm-macros
BuildRequires:  rustc-dev
BuildRequires:  crate(anyhow-1/default) >= 1.0.0
BuildRequires:  crate(base64-0.22/default) >= 0.22.0
BuildRequires:  crate(cargo-metadata-0.23/default) >= 0.23.0
BuildRequires:  crate(cc-1/default) >= 1.0.0
BuildRequires:  crate(cc-1/parallel) >= 1.0.0
BuildRequires:  crate(clap-4/default) >= 4.0.0
BuildRequires:  crate(clap-4/derive) >= 4.0.0
BuildRequires:  crate(clap-cargo-0.18/cargo-metadata) >= 0.18.0
BuildRequires:  crate(clap-cargo-0.18/clap) >= 0.18.0
BuildRequires:  crate(clap-cargo-0.18/default) >= 0.18.0
BuildRequires:  crate(either-1/default) >= 1.0.0
BuildRequires:  crate(flagset-0.4/default) >= 0.4.0
BuildRequires:  crate(heck-0.5/default) >= 0.5.0
BuildRequires:  crate(itertools-0.13/default) >= 0.13.0
BuildRequires:  crate(object-0.37/archive) >= 0.37.0
BuildRequires:  crate(object-0.37/coff) >= 0.37.0
BuildRequires:  crate(object-0.37/read-core) >= 0.37.0
BuildRequires:  crate(phf-0.11/default) >= 0.11.0
BuildRequires:  crate(phf-0.11/macros) >= 0.11.0
BuildRequires:  crate(proc-macro2-1/default) >= 1.0.0
BuildRequires:  crate(quote-1/default) >= 1.0.0
BuildRequires:  crate(regex-1/default) >= 1.0.0
BuildRequires:  crate(rustc-stable-hash-0.1/default) >= 0.1.2
BuildRequires:  crate(rustversion-1/default) >= 1.0.0
BuildRequires:  crate(serde-1/default) >= 1.0.0
BuildRequires:  crate(serde-1/derive) >= 1.0.0
BuildRequires:  crate(serde-1/rc) >= 1.0.0
BuildRequires:  crate(serde-json-1/default) >= 1.0.0
BuildRequires:  crate(syn-2/default) >= 2.0.0
BuildRequires:  crate(syn-2/extra-traits) >= 2.0.0
BuildRequires:  crate(tempfile-3/default) >= 3.0.0
BuildRequires:  crate(unicode-ident-1/default) >= 1.0.0

# cc_bindings_from_rs dynamically links librustc_driver from the system rustc.
Requires:       rust%{?_isa} = %{pkg_version rust}

%description
Crubit is a bidirectional C++ and Rust interoperability bindings generator.
This package provides rs_bindings_from_cc for generating Rust bindings from
C++ headers, together with cc_bindings_from_rs and cargo-cpp_api_from_rust for
generating C++ bindings from Rust crates.

%package        devel
Summary:        GN build files and support library sources for Crubit
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package provides the GN build files (BUILD.gn, crubit.gni) and Crubit
support library sources under %{_datadir}/crubit for downstream builds such as
Chromium.

%prep -a
rm -f Cargo.lock
# Drop [dev-dependencies] to avoid resolving unpackaged googletest/rstest.
find cargo -name Cargo.toml ! -path 'cargo/cc_bindings_from_rs/cargo-cpp_api_from_rust/Cargo.toml' \
    -exec sed -i '/^\[dev-dependencies\]/,$d' {} +

%build -p
# Build scripts pass Clang-only flags (-Wno-everything).
export CC=%{_libdir}/llvm%{llvm_maj_ver}/bin/clang
export CXX=%{_libdir}/llvm%{llvm_maj_ver}/bin/clang++
export CLANG_INCLUDE_PATH=%{_libdir}/llvm%{llvm_maj_ver}/include
export CLANG_LIB_DYLIB_PATH=%{_libdir}/llvm%{llvm_maj_ver}/lib
export CXXFLAGS="-DCRUBIT_LLVM_DEV_DATE=%{llvm_dev_date}"
export RUSTFLAGS="-L native=%{_libdir}/llvm%{llvm_maj_ver}/lib -l dylib=LLVM"

%build -a
unset CLANG_INCLUDE_PATH CLANG_LIB_DYLIB_PATH
RUSTC_SYSROOT_LIB="$(rustc --print sysroot)/lib"
RUSTC_TARGET_LIBDIR="$(rustc --print target-libdir)"
RUSTC_BOOTSTRAP=1 RUSTFLAGS="-C link-arg=-Wl,-rpath,${RUSTC_SYSROOT_LIB}:${RUSTC_TARGET_LIBDIR}" \
    cargo build --release --offline -p cc_bindings_from_rs -p cargo-cpp_api_from_rust

%install
install -Dm0755 target/release/rs_bindings_from_cc %{buildroot}%{_bindir}/rs_bindings_from_cc
install -Dm0755 target/release/cc_bindings_from_rs %{buildroot}%{_bindir}/cc_bindings_from_rs
install -Dm0755 target/release/cargo-cpp_api_from_rust %{buildroot}%{_bindir}/cargo-cpp_api_from_rust
install -dm0755 %{buildroot}%{_datadir}/crubit
install -pm0644 BUILD.gn crubit.gni %{buildroot}%{_datadir}/crubit/
cp -a support %{buildroot}%{_datadir}/crubit/

%check -p
# Only cargo-cpp_api_from_rust has offline Cargo tests.
export RUSTC_BOOTSTRAP=1
export RUST_TEST_FLAGS="-p cargo-cpp_api_from_rust"

%files
%doc README.md
%license LICENSE
%{_bindir}/rs_bindings_from_cc
%{_bindir}/cc_bindings_from_rs
%{_bindir}/cargo-cpp_api_from_rust

%files devel
%license LICENSE
%{_datadir}/crubit/

%changelog
%autochangelog
