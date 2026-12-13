# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           leptonica
Version:        1.87.0
Release:        %autorelease
Summary:        C library for efficient image processing and image analysis operations
License:        BSD-2-Clause
URL:            http://www.leptonica.org
VCS:            git:https://github.com/DanBloomberg/leptonica.git
#!RemoteAsset:  sha256:fa2b40c5caea96d1bb93a97486262aed8731b69ce25a84a6bf5d25323e33f631
Source0:        https://github.com/DanBloomberg/leptonica/archive/%{version}/%{name}-%{version}.tar.gz
BuildSystem:    cmake

BuildOption(conf):  -DBUILD_PROG=ON
BuildOption(conf):  -DSTRICT_CONF=ON
BuildOption(conf):  -DSW_BUILD=OFF

BuildRequires:  cmake
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libopenjp2)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libtiff-4)
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(libwebpmux)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  giflib-devel

%description
Leptonica is a pedagogically-oriented open source library containing
software that is broadly useful for image processing and image analysis
applications. The library supports many operations that are useful on
document images and natural images, including:

 * Rasterop (aka bitblt)
 * Affine transforms (scaling, translation, rotation, shear)
   on images of arbitrary pixel depth
 * Projective and bi-linear transforms
 * Binary and gray scale morphology, rank order filters, and
   convolution
 * Seed-fill and connected components
 * Image transformations with changes in pixel depth, both at
   the same scale and with scale change
 * Pixelwise masking, blending, enhancement, arithmetic ops, etc.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
The %{name}-devel package contains header files for developing
applications that use %{name}.

%package        tools
Summary:        Leptonica utility tools
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    tools
The %{name}-tools package contains leptonica utility tools for
converting images to PDF/PostScript and inspecting image files.

%install -a
# Compatibility symlink for applications linking with -llept
ln -s libleptonica.so %{buildroot}%{_libdir}/liblept.so

%check
# No ctest tests upstream; run a subset of the regression programs the way
# upstream's reg_wrapper.sh does (tests needing gnuplot are skipped).
cd prog
for t in adaptmap affine alphaops binarize binmorph1 blend1 colorquant \
         compare conncomp conversion dewarp gifio ioformats jpegio \
         jp2kio mtiff pixserial pngio pnmio rotate1 scale webpio writetext; do
    ../%{__cmake_builddir}/bin/${t}_reg generate
    ../%{__cmake_builddir}/bin/${t}_reg compare
done

%files
%doc README.html version-notes.html
%license leptonica-license.txt
%{_libdir}/libleptonica.so.6{,.*}

%files devel
%{_includedir}/%{name}/
%{_libdir}/libleptonica.so
%{_libdir}/liblept.so
%{_libdir}/pkgconfig/lept.pc
%{_libdir}/cmake/leptonica/

%files tools
%{_bindir}/convertfilestopdf
%{_bindir}/convertfilestops
%{_bindir}/convertformat
%{_bindir}/convertsegfilestopdf
%{_bindir}/convertsegfilestops
%{_bindir}/converttopdf
%{_bindir}/converttops
%{_bindir}/fileinfo
%{_bindir}/imagetops
%{_bindir}/xtractprotos

%changelog
%autochangelog
