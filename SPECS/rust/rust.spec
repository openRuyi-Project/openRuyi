# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: YunQiang Su <yunqiang@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: panglars <panghao.riscv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond rust_bin 0

# Preserve .rustc metadata sections in rustc-dev proc-macro shared objects.
%global _find_debuginfo_opts --keep-section '.rustc'
# Filter private sysroot shared objects under rustlib from global RPM Provides.
%global __provides_exclude_from ^%{_prefix}/lib/rustlib/

%global llvm_maj_ver 23
%ifarch x86_64
%global rust_arch x86_64-unknown-linux-gnu
%endif
%ifarch riscv64
%if "%{openruyi_riscv_arch}" == "-march=rva23u64"
%global rust_arch riscv64a23-unknown-linux-gnu
%else
%global rust_arch riscv64gc-unknown-linux-gnu
%endif
%endif

# We might use rust-rv64gc to bootstrap rust-rva23u64.
# PKG_CONFIG_ALLOW_CROSS let pkg-config work in this
# special "cross-compile" scenario.
%global rust_env PKG_CONFIG_ALLOW_CROSS=1
%global rust_env %{rust_env} LIBSSH2_SYS_USE_PKG_CONFIG=1
%global rust_env %{rust_env} RUST_BACKTRACE=1

Name:           rust
Version:        1.99.1
Release:        %autorelease
Summary:        Rust systems programming language
License:        MIT AND Apache-2.0
URL:            http://www.rust-lang.org/
VCS:            git:https://github.com/rust-lang/rust.git
#!RemoteAsset:  sha256:6451598a99e77f07571960f6b21d577399d3a30f33e80cbd2e3a4aae6535d265
Source0:        https://static.rust-lang.org/dist/rustc-%{version}-src.tar.xz
Source1:        rust-openruyi.toml.in

# Workaround permission issue when copying /usr/lib to stage0-sysroot.
# https://github.com/rust-lang/rust/issues/143735
# https://github.com/AOSC-Tracking/rustc/commit/ff025502e771540faa8d562bfe8906377f2db1e9
Patch1000:      1000-bootstrap-Workaround-for-system-stage0.patch

BuildRequires:  clang%{llvm_maj_ver}
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  llvm%{llvm_maj_ver}-devel
BuildRequires:  compiler-rt%{llvm_maj_ver}
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libgit2) >= 1.9.6
BuildRequires:  pkgconfig(libgit2) < 1.10.0
BuildRequires:  pkgconfig(liblzma)
BuildRequires:  pkgconfig(libssh2)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  python3
BuildRequires:  findutils
%if %{with rust_bin}
BuildRequires:  rust-bin >= 1.98.0
%else
BuildRequires:  rust >= 1.98.0
%endif
# For tests.
BuildRequires:  git-core
BuildRequires:  gdb
BuildRequires:  glibc-static
BuildRequires:  procps-ng

Conflicts:      rust-bin

Provides:       cargo = %{version}-%{release}
Provides:       cargo%{?_isa} = %{version}-%{release}

%description
A language empowering everyone to build reliable and efficient software.

# Split rustc-dev (~387 MiB installed) into a separate subpackage because it is
# only needed at build time by rustc_private tools (e.g. Crubit), avoiding
# bloating the main rust package and standard Rust buildroots.
%package     -n rustc-dev
Summary:        Rust compiler development libraries and metadata
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n rustc-dev
This package provides the rustc-dev component (compiler internal crate
metadata, libraries, and compiler sources) needed to build tools that use
rustc_private APIs.

%prep
%autosetup -n rustc-%{version}-src -p1
# `rust-src` installer needs this dir but we dont want to package it.
rm -rf src/llvm-project/libunwind/*

find . -type f -regex  ".*\.\(exe\|a\|dll\|lib\)$" -delete
find vendor -name .cargo-checksum.json -exec sed -i.uncheck -e 's/"files":{[^}]*}/"files":{ }/' '{}' '+'
sed 's/CLANG-MAJOR-VERSION/%{llvm_maj_ver}/' %{SOURCE1} > bootstrap.toml

%build
export %{rust_env}
%set_build_flags
./x build --target %{rust_arch} --host %{rust_arch}

%install
export %{rust_env}
%set_build_flags
DESTDIR=%{buildroot} ./x.py install --target %{rust_arch} --host %{rust_arch}
rm -rf %{buildroot}/usr/share/doc/docs

# Deduplicate librustc_driver*.so in rustc-dev against %{_prefix}/lib/.
for f in %{buildroot}%{_prefix}/lib/rustlib/%{rust_arch}/lib/librustc_driver-*.so; do
    if [ -f "$f" ] && [ -e "%{buildroot}%{_prefix}/lib/$(basename "$f")" ]; then
        ln -sf "../../../$(basename "$f")" "$f"
    fi
done

# Split rustc-dev files via its install manifest.
sed -n 's|^file:%{buildroot}\(%{_prefix}/lib/rustlib/%{rust_arch}/lib/.*\)|\1|p' \
    %{buildroot}%{_prefix}/lib/rustlib/manifest-rustc-dev > rustc-dev.files
sed 's|^|%exclude |' rustc-dev.files > rust-exclude.files

%check
export %{rust_env}
%set_build_flags
# Exclude this test due to our llvm has no arm target.
./x.py test --no-fail-fast --target %{rust_arch} --host %{rust_arch} \
            --exclude tests/run-make/rustdoc/target-modifiers || :
# Skip these 2 tests due to no network access.
./x.py test --no-fail-fast --target %{rust_arch} --host %{rust_arch} cargo \
            --test-args '--skip net_err_suggests_fetch_with_cli --skip publish_to_crates_io_warns' || :
./x.py test --no-fail-fast --target %{rust_arch} --host %{rust_arch} clippy
./x.py test --target %{rust_arch} --host %{rust_arch} rust-analyzer
./x.py test --target %{rust_arch} --host %{rust_arch} rustfmt

%files -f rust-exclude.files
%license COPYRIGHT LICENSE-APACHE LICENSE-MIT
%doc %{_defaultdocdir}/*
%{_bindir}/*
%{_prefix}/lib/*.so
%{_prefix}/lib/rustlib/*
%exclude %{_prefix}/lib/rustlib/manifest-rustc-dev
%exclude %{_prefix}/lib/rustlib/rustc-src
%{_libexecdir}/*
%{_mandir}/man1/*
%{_datadir}/zsh/site-functions/*
%{_sysconfdir}/bash_completion.d/*
%exclude %{_sysconfdir}/target-spec-json-schema.json

%files -n rustc-dev -f rustc-dev.files
%license COPYRIGHT LICENSE-APACHE LICENSE-MIT
%{_prefix}/lib/rustlib/manifest-rustc-dev
%{_prefix}/lib/rustlib/rustc-src

%changelog
%autochangelog
