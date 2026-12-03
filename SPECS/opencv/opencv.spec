# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Kimmy <yucheng.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond tests 0

Name:           opencv
Version:        5.1.0
Release:        %autorelease
Summary:        Open Source Computer Vision Library
License:        Apache-2.0
URL:            https://opencv.org
VCS:            git:https://github.com/opencv/opencv.git
#!RemoteAsset:  sha256:638c1dae7e37e45afea21aa217dc667ad7cf57acc66cdf652c074f1e0e5ad6d2
Source0:        https://github.com/opencv/opencv/archive/%{version}/opencv-%{version}.tar.gz
BuildSystem:    cmake

BuildOption(conf):  -DCMAKE_BUILD_TYPE=Release
BuildOption(conf):  -DCMAKE_SKIP_INSTALL_RPATH=ON
BuildOption(conf):  -DENABLE_PRECOMPILED_HEADERS=OFF
# Use system libraries instead of bundled 3rdparty
BuildOption(conf):  -DBUILD_ZLIB=OFF
BuildOption(conf):  -DBUILD_TIFF=OFF
BuildOption(conf):  -DBUILD_OPENJPEG=OFF
BuildOption(conf):  -DBUILD_JASPER=OFF
BuildOption(conf):  -DBUILD_JPEG=OFF
BuildOption(conf):  -DBUILD_PNG=OFF
BuildOption(conf):  -DBUILD_WEBP=OFF
BuildOption(conf):  -DBUILD_TBB=OFF
BuildOption(conf):  -DBUILD_PROTOBUF=OFF
BuildOption(conf):  -DPROTOBUF_UPDATE_FILES=ON
# Build options
BuildOption(conf):  -DBUILD_SHARED_LIBS=ON
BuildOption(conf):  -DBUILD_PERF_TESTS=OFF
BuildOption(conf):  -DBUILD_DOCS=OFF
BuildOption(conf):  -DBUILD_EXAMPLES=OFF
BuildOption(conf):  -DBUILD_opencv_apps=ON
BuildOption(conf):  -DBUILD_JAVA=OFF
# Enable pkgconfig generation
BuildOption(conf):  -DOPENCV_GENERATE_PKGCONFIG=ON
# Library features
BuildOption(conf):  -DWITH_EIGEN=ON
BuildOption(conf):  -DWITH_FFMPEG=ON
BuildOption(conf):  -DWITH_GSTREAMER=ON
BuildOption(conf):  -DWITH_GTK=ON
BuildOption(conf):  -DWITH_JASPER=ON
BuildOption(conf):  -DWITH_JPEG=ON
BuildOption(conf):  -DWITH_OPENJPEG=ON
BuildOption(conf):  -DWITH_OPENEXR=ON
BuildOption(conf):  -DWITH_PNG=ON
BuildOption(conf):  -DWITH_TIFF=ON
BuildOption(conf):  -DWITH_WEBP=ON
BuildOption(conf):  -DWITH_TBB=ON
BuildOption(conf):  -DWITH_V4L=ON
BuildOption(conf):  -DWITH_LAPACK=ON
BuildOption(conf):  -DWITH_PROTOBUF=ON
BuildOption(conf):  -DWITH_FLATBUFFERS=ON
BuildOption(conf):  -DWITH_OPENCL=ON
# Disable features not available or not needed
BuildOption(conf):  -DWITH_CUDA=OFF
BuildOption(conf):  -DWITH_VTK=OFF
BuildOption(conf):  -DWITH_IPP=OFF
BuildOption(conf):  -DWITH_VULKAN=OFF
BuildOption(conf):  -DWITH_QT=OFF
BuildOption(conf):  -DWITH_OPENGL=OFF
BuildOption(conf):  -DWITH_OPENVINO=OFF
BuildOption(conf):  -DWITH_1394=OFF
BuildOption(conf):  -DWITH_AVIF=OFF
# Disable setup_vars script generation
BuildOption(conf):  -DOPENCV_GENERATE_SETUPVARS=OFF
# Enable Python 3 bindings
BuildOption(conf):  -DBUILD_opencv_python3=ON
%if %{with tests}
BuildOption(conf):  -DBUILD_TESTS=ON
BuildOption(conf):  -DINSTALL_TESTS=ON
%else
BuildOption(conf):  -DBUILD_TESTS=OFF
BuildOption(conf):  -DINSTALL_TESTS=OFF
%endif

BuildRequires:  cmake
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(numpy)
BuildRequires:  pkgconfig(eigen3)
BuildRequires:  pkgconfig(gstreamer-1.0)
BuildRequires:  pkgconfig(gstreamer-app-1.0)
BuildRequires:  pkgconfig(gstreamer-base-1.0)
BuildRequires:  pkgconfig(gstreamer-pbutils-1.0)
BuildRequires:  pkgconfig(gstreamer-riff-1.0)
BuildRequires:  pkgconfig(gstreamer-video-1.0)
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavutil)
BuildRequires:  pkgconfig(libswscale)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libopenjp2)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libtiff-4)
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(OpenEXR)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  pkgconfig(tbb)
BuildRequires:  pkgconfig(protobuf)
BuildRequires:  jasper-devel
BuildRequires:  openblas-devel

%description
OpenCV (Open Source Computer Vision Library) is an open-source computer vision
and machine learning software library. OpenCV was built to provide a common
infrastructure for computer vision applications and to accelerate the use of
machine perception in the commercial products.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains the header files, development libraries, and cmake
configuration files needed for developing applications that use OpenCV.

%package     -n python-opencv-python
Summary:        Python 3 bindings for OpenCV
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       python3dist(numpy)
Provides:       python3-opencv-python = %{version}-%{release}
%python_provide python3-opencv-python

%description -n python-opencv-python
This package provides the cv2 Python module that allows Python applications
to use the computer vision and machine learning functions provided by OpenCV.

%generate_buildrequires
cd modules/python/package
%pyproject_buildrequires

%build -a
cd %{__cmake_builddir}/python_loader/
%pyproject_wheel

%install -a
cd %{__cmake_builddir}/python_loader/
%pyproject_install
%pyproject_save_files cv2
# Hacking out import error. https://github.com/openRuyi-Project/openRuyi/issues/998
sed -i "s#'%{_builddir}.*'#'%{python3_sitelib}/cv2/python-%{python3_version}'#" %{buildroot}%{python3_sitelib}/cv2/config-*.py

# OpenCV test suite requires test data (opencv_extra repo), network access,
# and display capabilities unavailable inside the OBS build chroot.
%check

%files
%doc README.md
%license LICENSE
%{_bindir}/opencv_*
%{_libdir}/libopencv_*.so.*
%dir %{_datadir}/opencv5
%{_datadir}/opencv5/valgrind.supp
%{_datadir}/opencv5/valgrind_3rdparty.supp
%license %{_datadir}/licenses/opencv5/

%files devel
%{_includedir}/opencv5
%{_libdir}/libopencv_*.so
%{_libdir}/cmake/opencv5
%{_libdir}/pkgconfig/opencv5.pc

%files -n python-opencv-python
%{python3_sitelib}/opencv*.dist-info
%{python3_sitelib}/cv2

%changelog
%autochangelog
