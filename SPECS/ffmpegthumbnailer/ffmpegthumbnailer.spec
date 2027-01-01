# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           ffmpegthumbnailer
Version:        2.4.2
Release:        %autorelease
Summary:        Video thumbnail generator using FFmpeg
License:        GPL-2.0-or-later
URL:            https://github.com/dirkvdb/ffmpegthumbnailer
#!RemoteAsset:  sha256:56816a9e3f9fc2a86d37cbc970933f826937ddc4e48733748085ca72ffa776d6
Source0:        https://github.com/dirkvdb/ffmpegthumbnailer/archive/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildSystem:    cmake

BuildOption(conf):  -DENABLE_TESTS=ON
BuildOption(conf):  -DENABLE_STATIC=OFF

BuildRequires:  cmake
BuildRequires:  ffmpeg
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavfilter)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavutil)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libswscale)

%description
FFmpegThumbnailer creates video thumbnails using FFmpeg's decoding libraries.
It provides a command-line utility and a reusable thumbnail generation library.

%package        devel
Summary:        Development files for ffmpegthumbnailer
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers and pkg-config metadata for applications using the FFmpegThumbnailer
thumbnail generation library.

%files
%doc README.md
%license COPYING
%{_bindir}/ffmpegthumbnailer
%{_libdir}/libffmpegthumbnailer.so.5*
%{_mandir}/man1/ffmpegthumbnailer.1*

%files devel
%{_includedir}/libffmpegthumbnailer/
%{_libdir}/libffmpegthumbnailer.so
%{_libdir}/pkgconfig/libffmpegthumbnailer.pc

%changelog
%autochangelog
