# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           libva-utils
Version:        2.24.0
Release:        %autorelease
Summary:        Tools for VA-API (vainfo) and test programs
License:        MIT
URL:            https://github.com/intel/libva-utils
VCS:            git:https://github.com/intel/libva-utils.git
#!RemoteAsset:  sha256:bf959a1ced3cde8176a7ff50ad358ee98e93301ac068581a8b2617c5b83afcb3
Source:         https://github.com/intel/libva-utils/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildSystem:    meson

BuildOption(conf):  -Ddrm=true
BuildOption(conf):  -Dx11=true
BuildOption(conf):  -Dwayland=true
BuildOption(conf):  -Dtests=false

BuildRequires:  meson
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libva) >= 1.23.0
BuildRequires:  pkgconfig(libva-drm)
BuildRequires:  pkgconfig(libva-wayland)
BuildRequires:  pkgconfig(libva-x11)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(x11)

%description
libva-utils is a collection of utilities and examples for the Video
Acceleration API (VA-API). It includes vainfo, which reports the VA-API
driver and the supported profiles and entrypoints, and a set of
decode, encode and video processing sample programs.

%files
%doc NEWS README.md
%license COPYING
%{_bindir}/vppsharpness
%{_bindir}/vppscaling_n_out_usrptr
%{_bindir}/vppscaling_csc
%{_bindir}/vpphdr_tm
%{_bindir}/vppdenoise
%{_bindir}/vppchromasitting
%{_bindir}/vppblending
%{_bindir}/vpp3dlut
%{_bindir}/vp9enc
%{_bindir}/vp8enc
%{_bindir}/vavpp
%{_bindir}/vainfo
%{_bindir}/vacopy
%{_bindir}/sfcsample
%{_bindir}/putsurface_wayland
%{_bindir}/putsurface
%{_bindir}/mpeg2vldemo
%{_bindir}/mpeg2vaenc
%{_bindir}/loadjpeg
%{_bindir}/jpegenc
%{_bindir}/hevcencode
%{_bindir}/h264encode
%{_bindir}/avcstreamoutdemo
%{_bindir}/avcenc
%{_bindir}/av1encode

%changelog
%autochangelog
