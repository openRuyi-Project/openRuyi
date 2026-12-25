# SPDX-FileCopyrightText: (C) 2025, 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025, 2026 openRuyi Project Contributors
# SPDX-FileContributor: Icenowy Zheng <uwu@icenowy.me>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond tests 0

# Mesa upstream now prohibits building w/ LTO
%global _lto_cflags %{nil}
# Mesa contains some features not applicable to Linux that must be disabled
%global __meson_auto_features disabled
%global llvm_maj_ver 23

%global ___build_pre \
	set -x	\
	export LLVM_CONFIG=/usr/bin/llvm-config-%{llvm_maj_ver} \
	set +x	\
        %{?___build_pre}

Name:           mesa
Summary:        The Mesa 3D graphics library
Version:        26.3.2
Release:        %autorelease
License:        MIT
URL:            https://mesa3d.org/
VCS:            git:https://gitlab.freedesktop.org/mesa/mesa
#!RemoteAsset:  sha256:a517285df253e605b5f5cb3ed600c2b2d44540e32ce46aa118d244bec89b103d
Source:         https://archive.mesa3d.org/mesa-%{version}.tar.xz
BuildSystem:    meson

# Backport some commits from main for newer revision of !37115
Patch1:         mesa-26.3.2-zink-backport.patch
# Allow Zink to run w/o nullDescriptor for libVK_IMG
# May also benefit the performance of Mesa PowerVR
# See FD.o gitlab mesa/mesa MRs: !37115
Patch2:         mesa-26.3.2-zink-remove-nulldescriptor-requirement.patch
# Patches for proper Zink kmsro operation on libVK_IMG
# Might be never submitted because of the status of !37115
Patch3:         mesa-26.3.2-zink-kmsro-for-img-blob.patch
# Patches to fix CTS 1.4.6.x failures and advertise K3 BXM-4-64 as conformant
# See FD.o gitlab mesa/mesa MRs: !46452 !46329
Patch4:         mesa-26.3.2-pvr-conformance.patch
# Backport the llvmpipe test fix for rounding on the generic fallback path.
# Merged upstream in https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/46048
Patch5:         1000-llvmpipe-fix-fallback-round-test.patch

BuildOption(conf):  -Dgallium-drivers=llvmpipe,softpipe,r300,r600,radeonsi,nouveau,virgl,iris,etnaviv,zink,crocus
BuildOption(conf):  -Dvulkan-drivers=amd,intel,swrast,imagination,virtio,gfxstream,intel_hasvk,nouveau
BuildOption(conf):  -Dplatforms=x11,wayland

BuildOption(conf):  -Degl=enabled
BuildOption(conf):  -Dglx=dri
BuildOption(conf):  -Dgles1=enabled
BuildOption(conf):  -Dgles2=enabled
BuildOption(conf):  -Dopengl=true
BuildOption(conf):  -Dgbm=enabled
BuildOption(conf):  -Dglvnd=enabled

BuildOption(conf):  -Dllvm=enabled
BuildOption(conf):  -Dshared-llvm=enabled
BuildOption(conf):  -Ddraw-use-llvm=true
BuildOption(conf):  -Damd-use-llvm=true
BuildOption(conf):  -Dllvm-orcjit=true

BuildOption(conf):  -Dxmlconfig=enabled
BuildOption(conf):  -Dexpat=enabled
BuildOption(conf):  -Dshader-cache=enabled
BuildOption(conf):  -Dvalgrind=disabled
BuildOption(conf):  -Dlibunwind=enabled
BuildOption(conf):  -Dlmsensors=enabled
BuildOption(conf):  -Dzlib=enabled
BuildOption(conf):  -Dzstd=enabled
BuildOption(conf):  -Dallow-kcmp=enabled
BuildOption(conf):  -Dspirv-tools=enabled
BuildOption(conf):  -Ddisplay-info=enabled

# FIXME:  enable it when Rust dependency packaging is ready
BuildOption(conf):  -Dgallium-rusticl=false
BuildOption(conf):  -Dgallium-va=enabled

BuildOption(conf):  -Dvulkan-manifest-per-architecture=false
BuildOption(conf):  -Dvulkan-layers=device-select,overlay,screenshot,vram-report-limit
BuildOption(conf):  -Dxlib-lease=enabled
%if %{with tests}
BuildOption(conf):  -Dbuild-tests=true
BuildOption(conf):  -Dinstall-intel-gpu-tests=true
%else
BuildOption(conf):  -Dinstall-intel-gpu-tests=false
%endif

BuildRequires:  meson
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(mako)
BuildRequires:  python3dist(pyyaml)
BuildRequires:  python3dist(pycparser)
BuildRequires:  flex
BuildRequires:  bison
BuildRequires:  glslang
BuildRequires:  rust
BuildRequires:  bindgen
BuildRequires:  cbindgen
BuildRequires:  pkgconfig(zlib)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libdrm_amdgpu)
BuildRequires:  pkgconfig(libdrm_intel)
BuildRequires:  pkgconfig(expat)
BuildRequires:  pkgconfig(libclc)
BuildRequires:  pkgconfig(libelf)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libdisplay-info)
BuildRequires:  pkgconfig(libunwind)
BuildRequires:  pkgconfig(libglvnd)
BuildRequires:  pkgconfig(LLVMSPIRVLib) >= %{llvm_maj_ver}
BuildRequires:  pkgconfig(LLVMSPIRVLib) < %[ %{llvm_maj_ver} + 1 ]
BuildRequires:  pkgconfig(SPIRV-Tools)
BuildRequires:  pkgconfig(x11) >= 1.6
BuildRequires:  pkgconfig(xcb) >= 1.13
BuildRequires:  pkgconfig(xrandr) >= 1.3
BuildRequires:  pkgconfig(glproto) >= 1.4.14
BuildRequires:  pkgconfig(xshmfence) >= 1.1
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xcb-keysyms)
BuildRequires:  pkgconfig(xxf86vm)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-egl-backend)
BuildRequires:  pkgconfig(libva)
BuildRequires:  pkgconfig(venus-protocol)
BuildRequires:  pkgconfig(vulkan)
# FIXME: use crate(xxx) when it's allowed by pre-commit hook
BuildRequires:  rust-syn-2 >= 2.0.87
BuildRequires:  rust-quote-1 >= 1.0.35
BuildRequires:  rust-proc-macro2-1 >= 1.0.86
BuildRequires:  rust-rustc-hash-2 >= 2.1.1
BuildRequires:  rust-paste-1 >= 1.0.14
BuildRequires:  rust-unicode-ident-1 >= 1.0.12
BuildRequires:  lm_sensors-devel
BuildRequires:  zstd-devel
BuildRequires:  llvm%{llvm_maj_ver}-devel
BuildRequires:  clang%{llvm_maj_ver}-devel

%description
Mesa is a 3D graphics library containing implementation of OpenGL (along with
related APIs such as OpenGL ES / EGL), Vulkan and some other arbitary
acceleration APIs (e.g. libva).

%package     -n libgbm
Summary:        The GBM buffer management library

%description -n libgbm
GBM is a graphics buffer management library mainly for allocating graphics
buffers without the invocation of window systems (useful for display servers
themselves, headless multiple-application graphics acceleration, etc).

This package contains the libgbm entry point library, which just behaves as
a loader of different backends. Backends are provided by either Mesa or
other proprietary vendors.

%package     -n libgbm-devel
Summary:        Development files for libgbm
Requires:       libgbm = %{version}-%{release}

%description -n libgbm-devel
This package contains development files for libgbm, for either calling it or
implementing backends for it.

%package        drirc
Summary:        The default drirc configuration files
BuildArch:      noarch

%description    drirc
This package contains the default drirc configuration files for Mesa, which
behave as an application quirk database.

%package        gallium
Summary:        The core gallium driver file
# Open code to allow any version of drirc, for mixing gallium part and
# vulkan part from different Mesa releases if needed
Requires:       %{name}-drirc
# Recommend Vulkan drivers for Zink operation (newer Nouveau and PowerVR
# are Vulkan only and use Zink as their gallium driver)
Recommends:     %{name}-vulkan-drivers

%description    gallium
This package contains a shared library that holds all core code for gallium
drivers (GL/DRI loader/others).

%package        gl
Summary:        The gallium-based GL driver
Requires:       %{name}-gallium = %{version}-%{release}

%description    gl
This package contains the implementation of GL-related APIs (Desktop OpenGL,
OpenGL ES, EGL and GLX) based on Gallium, along with the dri gbm backend,
which is coupled with the EGL implementation.

%package        gl-ext-headers
Summary:        Extra headers for Mesa EGL extensions
BuildArch:      noarch

%description    gl-ext-headers
This package contains extra headers with definitions for some EGL extensions
implemented by Mesa, which are not available from Khronos.

%package        dril
Summary:        The gallium DRI loader entry libraries
Requires:       %{name}-gl = %{version}-%{release}

%description    dril
This package contains DRI loader entry libraries, which are available for
X.org server to implement AIGLX.

%package        dril-devel
Summary:        The gallium DRI loader development files
Requires:       %{name}-dril = %{version}-%{release}
BuildArch:      noarch

%description    dril-devel
This package contains development-related files for the DRI loader interface,
including a header file describing the interface and a pkgconfig file.

%package        va
Summary:        The gallium-based libva hardware video codec driver
Requires:       %{name}-gallium = %{version}-%{release}

%description    va
This package contains libva drivers based on Gallium.

%package        vulkan-drivers
Summary:        Vulkan drivers provided by Mesa
%if %{with tests}
License:        MIT AND BSD-3-Clause
%endif
# See the comment at gallium subpackage above about why open-coding version
Requires:       %{name}-drirc

%description    vulkan-drivers
This package contains Vulkan drivers provided as part of Mesa project, which
are to be loaded by the Khronos Vulkan loader.

%package        vulkan-layers
Summary:        Vulkan layers provided by Mesa

%description    vulkan-layers
This package contains Vulkan layers provided as part of Mesa project, which
are to be loaded by the Khronos Vulkan loader, and can be used even for
non-Mesa drivers.

%prep -a
# The .wrap files shipped by Mesa hardcodes a version number (which seems to be
# the minimal requirement). Here, in semantics versioning we trust, so oR-shipped
# version is wrapped instead.
update_crate_wrap() {
    local dirname wrapfile cachedir
    dirname="$(ls -d /usr/share/cargo/registry/"$1"*)"
    test -d "$dirname" || exit 1
    wrapfile="%{_vpath_srcdir}/subprojects/$1-rs.wrap"
    test -e "$wrapfile" || exit 1
    cachedir="%{_vpath_srcdir}/subprojects/packagecache/"
    mkdir -p "$cachedir"
    cp -r "$dirname" "$cachedir"
    cat > "$wrapfile" << EOF
[wrap-file]
directory = $(basename "$dirname")
patch_directory = $1-rs
EOF
}

update_crate_wrap unicode-ident-1
update_crate_wrap proc-macro2-1
update_crate_wrap quote-1
update_crate_wrap syn-2
update_crate_wrap rustc-hash-2
update_crate_wrap paste-1

%files -n libgbm
%{_libdir}/libgbm.so.1*

%files -n libgbm-devel
%{_libdir}/libgbm.so
%{_includedir}/gbm.h
%{_includedir}/gbm_backend_abi.h
%{_libdir}/pkgconfig/gbm.pc

%files drirc
%{_datadir}/drirc.d/*.conf

%files gallium
%{_libdir}/libgallium-%{version}.so

%files gl
%{_libdir}/libEGL_mesa.so*
%{_libdir}/libGLX_mesa.so*
%{_libdir}/gbm/dri_gbm.so
%{_datadir}/glvnd/egl_vendor.d/50_mesa.json

%files gl-ext-headers
%{_includedir}/EGL/eglext_angle.h
%{_includedir}/EGL/eglmesaext.h

%files dril
%{_libdir}/dri/*_dri.so

%files dril-devel
%{_includedir}/GL/internal/dri_interface.h
%{_libdir}/pkgconfig/dri.pc

%files va
%{_libdir}/dri/*_drv_video.so

%files vulkan-drivers
%if %{with tests}
%license src/gtest/src/gtest-all.cc
%endif
%{_libdir}/libvulkan_*.so
%{_datadir}/vulkan/icd.d/*.json
%if %{with tests}
%{_bindir}/intel_*_mi_builder_test
%endif

%files vulkan-layers
%{_libdir}/libVkLayer_*.so
%{_datadir}/vulkan/*_layer.d/*.json
%{_bindir}/mesa-*-control.py

%changelog
%autochangelog
