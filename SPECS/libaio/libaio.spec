# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           libaio
Version:        0.3.113
Release:        %autorelease
Summary:        Linux-Native Asynchronous I/O Access Library
License:        LGPL-2.1-or-later
URL:            https://codeberg.org/jmoyer/libaio
VCS:            git:https://codeberg.org/jmoyer/libaio.git
#!RemoteAsset:  sha256:bb4807cc5fd5320242e286be2372597851fa0a23e14d4386cf045d3fcef0d8d9
Source0:        https://codeberg.org/jmoyer/libaio/archive/libaio-%{version}.tar.gz

# test failing for multilib
Patch0:         libaio-fix-test-off64_t.patch

BuildSystem:    autotools

BuildOption(install):  libdir=%{_libdir}

BuildRequires:  gcc
BuildRequires:  make

%description
The Linux-native asynchronous I/O (AIO) facility has a richer API and
capability set than the POSIX AIO facility. This library provides the
Linux-native API for AIO.

%package        devel
Summary:        Development Files for Linux-native Asynchronous I/O Access
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package provides the header files and libraries needed to develop
applications using the Linux-native asynchronous I/O facility.

%prep
%autosetup -n %{name} -p1

# No conf
%conf

%install -a
mkdir -p %{buildroot}%{_libdir}/pkgconfig
cat > %{buildroot}%{_libdir}/pkgconfig/libaio.pc << EOF
prefix=%{_prefix}
libdir=%{_libdir}
includedir=%{_includedir}

Name: libaio
Description: Linux-native asynchronous I/O access library
Version: %{version}
Libs: -laio
Cflags: -I\${includedir}
EOF

rm %{buildroot}%{_libdir}/*.a
mkdir -p %{buildroot}%{_mandir}/man3
install -p -m 0644 man/*.3 %{buildroot}%{_mandir}/man3/

# The full check target needs mount -o loop for extracheck. Run partcheck
# in the build chroot. partcheck covers io_setup, io_submit, and the event
# tests. The full check runs as root on real hardware.
%check
make partcheck

%files
%license COPYING
%{_libdir}/libaio.so.1
%{_libdir}/libaio.so.1.*

%files devel
%doc TODO
%{_includedir}/libaio.h
%{_libdir}/libaio.so
%{_libdir}/pkgconfig/libaio.pc
%{_mandir}/man3/*

%changelog
%autochangelog
