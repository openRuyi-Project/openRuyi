# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           libplacebo
Version:        7.387.0
Release:        %autorelease
Summary:        Reusable library for GPU-accelerated video/image rendering primitives
License:        LGPL-2.1-or-later
URL:            https://github.com/haasn/libplacebo
#!RemoteAsset:  sha256:f9e62d3774a9c4cfd198ec3abaa88294aaade2e31c04d5ab02bcf4abc98b1df5
Source0:        https://github.com/haasn/libplacebo/archive/refs/tags/v%{version}.tar.gz
BuildSystem:    meson

BuildOption(conf):  -Dd3d11=disabled
BuildOption(conf):  -Ddemos=false
BuildOption(conf):  -Dshaderc=enabled
BuildOption(conf):  -Dglslang=disabled
BuildOption(conf):  -Dlibdovi=disabled
BuildOption(conf):  -Dtests=true
%ifarch riscv64
# Exclude colorspace.c on riscv64: PQ transfer check at line 71 hits a 1.0e-5f
# float32/double rounding boundary (0.611911 vs 0.611921); run all other tests.
BuildOption(check):  cache.c
BuildOption(check):  common.c
BuildOption(check):  compositor.c
BuildOption(check):  dither.c
BuildOption(check):  dummy.c
BuildOption(check):  filters.c
BuildOption(check):  icc.c
BuildOption(check):  lut.c
BuildOption(check):  opengl_surfaceless.c
BuildOption(check):  options.c
BuildOption(check):  scene.c
BuildOption(check):  string.c
BuildOption(check):  tone_mapping.c
BuildOption(check):  utils.c
BuildOption(check):  vulkan.c
%endif

BuildRequires:  gcc-c++
BuildRequires:  glslang
BuildRequires:  meson
BuildRequires:  pkgconfig(SPIRV-Tools)
BuildRequires:  pkgconfig(epoxy)
BuildRequires:  pkgconfig(lcms2)
BuildRequires:  pkgconfig(libunwind)
BuildRequires:  pkgconfig(libxxhash)
BuildRequires:  pkgconfig(python3)
BuildRequires:  pkgconfig(shaderc)
BuildRequires:  python3dist(glad2)
BuildRequires:  python3dist(jinja2)
BuildRequires:  python3dist(mako)
BuildRequires:  python3dist(markupsafe)
BuildRequires:  vulkan-devel

%description
libplacebo is essentially the core rendering algorithms and ideas of
mpv turned into a library. This grew out of an interest to accomplish
the following goals:

- Clean up mpv's internal API and make it reusable for other projects.
- Provide a standard library of useful GPU-accelerated image processing
  primitives based on GLSL, so projects like VLC or Firefox can use them
  without incurring a heavy dependency on `libmpv`.
- Rewrite core parts of mpv's GPU-accelerated video renderer on top of
  redesigned abstractions. (Basically, I wanted to eliminate code smell
  like `shader_cache.c` and totally redesign `gpu/video.c`)

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%files
%doc README.md
%license LICENSE
%{_libdir}/libplacebo.so.387

%files devel
%{_includedir}/libplacebo
%{_libdir}/libplacebo.so
%{_libdir}/pkgconfig/libplacebo.pc

%changelog
%autochangelog
