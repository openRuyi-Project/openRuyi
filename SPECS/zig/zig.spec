# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The stage3 linker consumes native objects from the CMake-built zigcpp archive.
%global _lto_cflags %{nil}

Name:           zig
Version:        0.17.1
Release:        %autorelease
Summary:        Zig compiler and standard library
License:        MIT AND Apache-2.0 WITH LLVM-exception AND Apache-2.0 AND BSD-1-Clause AND BSD-2-Clause AND BSD-3-Clause AND BSD-4-Clause AND Beerware AND ISC AND MIT-CMU AND ZPL-2.1 AND LGPL-2.1-or-later AND GPL-2.0-only WITH Linux-syscall-note AND GPL-2.0-or-later WITH Linux-syscall-note AND GPL-1.0-or-later WITH Linux-syscall-note AND LGPL-2.0-or-later WITH Linux-syscall-note AND LGPL-2.1-only WITH Linux-syscall-note AND LGPL-2.1-or-later WITH Linux-syscall-note AND LicenseRef-openRuyi-Public-Domain
URL:            https://ziglang.org/
VCS:            git:https://codeberg.org/ziglang/zig.git
#!RemoteAsset:  sha256:1e89bf06610b769a8c77676c6c8d54b093a0db60f4891f2f91014829012f0e24
Source0:        https://ziglang.org/download/%{version}/zig-%{version}.tar.xz
BuildSystem:    cmake

# Match the target initializers to the backends provided by llvm22.
Patch2000:      2000-match-llvm22-targets.patch
# Static LLD uses zlib and Zstandard even when LLVM is linked dynamically.
Patch2001:      2001-link-lld-compression-libraries.patch
# Avoid GCC OOM and idle timeouts when compiling throwaway zig1.c and zig2.c on riscv64.
Patch2002:      2002-reduce-bootstrap-memory.patch

BuildOption(conf):  -DZIG_SHARED_LLVM=ON
BuildOption(conf):  -DZIG_TARGET_MCPU=baseline
BuildOption(conf):  -DZIG_PIE=ON
BuildOption(conf):  -DZIG_EXTRA_BUILD_ARGS=--build-id=sha1
BuildOption(conf):  -DZIG_VERSION=%{version}
BuildOption(conf):  -DCMAKE_PREFIX_PATH=%{_libdir}/llvm22

BuildRequires:  clang22-devel
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  lld22-devel
BuildRequires:  llvm22-devel
BuildRequires:  pkgconfig(libunwind)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(zlib)

%description
Zig is a general-purpose programming language and toolchain. The compiler
includes a build system, a C and C++ compiler driver, and the standard
library and system headers used for native and cross compilation.

%build -p
export ZIG_GLOBAL_CACHE_DIR="$PWD/.zig-global-cache"

# Upstream cmake/install.cmake runs zig2 again with an absolute prefix and
# ignores DESTDIR. Copy the same stage3 tree produced by the default target.
%install
install -Dpm0755 %{__cmake_builddir}/stage3/bin/zig %{buildroot}%{_bindir}/zig
# Zig resolves its library relative to the executable at ../lib/zig.
install -d %{buildroot}%{_prefix}/lib
cp -a %{__cmake_builddir}/stage3/lib/zig %{buildroot}%{_prefix}/lib/

# Keep third-party notices distinct when several libraries use the same filename.
install -d notices
for file in lib/libc/glibc/LICENSES lib/libc/mingw/COPYING lib/libc/musl/COPYRIGHT \
            lib/libc/wasi/LICENSE* lib/libc/wasi/fts/musl-fts/COPYING \
            lib/libc/wasi/libc-bottom-half/cloudlibc/LICENSE lib/*/LICENSE.TXT
do
    cp --parents -p "$file" notices/
done

# Zig records project-relative source paths under the compilation unit's
# directory. Resolve them for debugedit without changing the installed tree.
mkdir lib/lib
ln -s ../compiler_rt ../compiler_rt.zig ../std lib/lib/
ln -s ../lib ../.zig-cache ../.zig-global-cache src/
ln -s ../.zig-global-cache lib/

# The upstream suites use the Zig build runner instead of CTest.
%check
export ZIG_GLOBAL_CACHE_DIR="$PWD/.zig-global-cache"
zig=%{buildroot}%{_bindir}/zig
# Check the installed compiler version.
test "$("$zig" version)" = "%{version}"
# Run the native behavior and standard library suites on each OBS host.
# The cross-target matrix requires emulators and extra target runtimes.
# Release archives lack Git metadata. Run the suites serially with the
# memory budget declared by the standard library test step.
"$zig" build test-behavior test-std -Dversion-string=%{version} -Dno-matrix -j1 --maxrss 9600000000 --summary all
# Verify that the installed driver compiles, links and executes a C program.
echo 'int main(void) { return 0; }' > smoke.c
"$zig" cc smoke.c -o smoke
./smoke

%files
%doc README.md
%license LICENSE notices
%{_bindir}/zig
%{_prefix}/lib/zig/

%changelog
%autochangelog
