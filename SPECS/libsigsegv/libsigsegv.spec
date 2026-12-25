# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Suyun114 <ziyu.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           libsigsegv
Version:        2.16
Release:        %autorelease
Summary:        Library for Handling Page Faults in User Mode
License:        GPL-2.0-or-later
URL:            https://www.gnu.org/software/libsigsegv/
VCS:            git:https://git.savannah.gnu.org/git/libsigsegv.git
#!RemoteAsset:  sha256:f8b2fac06c091fc29d6474733d118dc163ed7cd6be4783240d31ad7af11efa30
Source0:        https://ftpmirror.gnu.org/gnu/%{name}/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:616a2d7273825b1e9e820d82fc6c04a4a06d93bba0ccb1363308ddf8a90ada50
Source1:        https://ftpmirror.gnu.org/gnu/%{name}/%{name}-%{version}.tar.gz.sig
BuildSystem:    autotools

BuildOption(conf):  --enable-shared

%description
This is a library for handling page faults in user mode. A page fault occurs
when a program tries to access to a region of memory that is currently not
available.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This is a library for handling page faults in user mode. A page fault occurs
when a program tries to access to a region of memory that is currently not
available.

%files
%license COPYING
%doc AUTHORS ChangeLog* NEWS PORTING README
%{_libdir}/libsigsegv.so.*

%files devel
%{_includedir}/sigsegv.h
%{_libdir}/libsigsegv.so
%{_libdir}/libsigsegv.a

%changelog
%autochangelog
