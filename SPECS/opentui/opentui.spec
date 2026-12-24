# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           opentui
Version:        0.9.18
Release:        %autorelease
Summary:        Native rendering library for terminal user interfaces
License:        Apache-2.0 AND (Apache-2.0 WITH LLVM-exception) AND BSD-3-Clause AND MIT AND MIT-0 AND Unicode-3.0
URL:            https://opentui.com/
VCS:            git:https://github.com/anomalyco/opentui.git
#!RemoteAsset:  sha256:3bc32f384a5e7affa4e28dae1f9839424141ca490fb49a8d63776657ed15c84b
Source0:        https://github.com/anomalyco/opentui/archive/refs/tags/v%{version}.tar.gz#/opentui-%{version}.tar.gz

# Enable RISC-V graphics, terminal emulation and native ABI tests.
Patch2000:      2000-support-riscv64-linux.patch
# Give the shared library a SONAME matching OT_CONTEXT_ABI_VERSION.
Patch2001:      2001-version-context-library.patch
# Skip FFmpeg video tests when the optional video decoder is disabled.
Patch2002:      2002-skip-video-tests-when-disabled.patch

# The native build checks all three Zig version components.
BuildRequires:  zig >= 0.17.1
BuildRequires:  zig <= 0.17.1

%description
OpenTUI provides a native rendering engine for terminal applications.
Its C API manages terminal sessions, text buffers, layout, input events,
and images.

%package        devel
Summary:        C headers and linker symlink for OpenTUI
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
The development package contains the C header and linker symlink for
applications using the OpenTUI context and session API.

%prep
%autosetup -p1
cd packages/native
sh src/vendor/update-zig-deps.sh --check
sh scripts/prepare-zig-deps.sh

# Zig builds the native library directly without JavaScript workspace dependencies.
%build
# Keep the cache outside the native build directory so that Zig prints
# absolute paths to the C++ archives required by bundle-libcxx.zig.
export ZIG_GLOBAL_CACHE_DIR="$PWD/.zig-global-cache"
cd packages/native
zig build -Doptimize=ReleaseFast -Dvideo=false %{?_smp_mflags} --summary all

%install
cd packages/native
lib=lib/%{_arch}-linux
install -d %{buildroot}%{_libdir}
cp -a "$lib"/libopentui.so* %{buildroot}%{_libdir}/
install -Dpm0644 "$lib"/opentui.h %{buildroot}%{_includedir}/opentui.h
# Retain distinct license texts for components with identical file names.
install -d ../../notices
for file in THIRD_PARTY_LICENSES/LLVM THIRD_PARTY_LICENSES/YOGA THIRD_PARTY_LICENSES/ZIG zig-deps/ghostty/LICENSE \
            zig-deps/uucode-*/LICENSE.md src/vendor/stb/LICENSE src/vendor/lcms2/LICENSE \
            src/vendor/wuffs/LICENSE src/vendor/libwebp/COPYING src/vendor/libwebp/PATENTS
do
    cp --parents -p "$file" ../../notices/
done

# Resolve Zig's generated source paths relative to the compilation unit.
ln -s ../.zig-cache src/

%check
export ZIG_GLOBAL_CACHE_DIR="$PWD/.zig-global-cache"
cd packages/native
# The X11 fallback test binds a temporary socket without an X server.
mkdir -p /tmp/.X11-unix
# Run the native suite, C ABI tests and the example without FFmpeg video decoding.
sh scripts/test.sh -Dvideo=false %{?_smp_mflags}
# Compile and run the C acceptance test against the installed release library.
%{__cc} %{build_cflags} -std=c11 -I%{buildroot}%{_includedir} src/tests/context-abi.c \
    -L%{buildroot}%{_libdir} %{build_ldflags} -lopentui -pthread -lm -o context-abi
LD_LIBRARY_PATH=%{buildroot}%{_libdir} ./context-abi

%files
%doc packages/native/README.md
%license LICENSE notices
%{_libdir}/libopentui.so.2
%{_libdir}/libopentui.so.2.0.0

%files devel
%{_includedir}/opentui.h
%{_libdir}/libopentui.so

%changelog
%autochangelog
