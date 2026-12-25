# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global _test_target test

Name:           expect
Version:        5.45.4
Release:        %autorelease
Summary:        A Tool for Automating Interactive Programs
License:        OpenRuyi-Public-Domain
URL:            https://core.tcl-lang.org/expect/
# VCS: TODO: Protentially cvs https://sourceforge.net/p/expect/code/
#!RemoteAsset:  sha256:49a7da83b0bdd9f46d04a04deec19c7767bb9a323e40c4781f89caf760b92c34
Source:         https://downloads.sourceforge.net/expect/expect%{version}.tar.gz
BuildSystem:    autotools

Patch1:         0001-expect.patch
Patch2:         0002-expect-fixes.patch
Patch3:         0003-expect-log.patch
Patch4:         0004-config-guess-sub-update.patch
Patch5:         0005-expect-errorfd.patch
Patch6:         0006-expect-5.45-format-security.patch
Patch7:         0007-expect-fix-implicit.patch

BuildOption(prep):  -p0 -n %{name}%{version}
BuildOption(conf):  --with-tcl=%{_libdir}
BuildOption(conf):  --with-tk=no_tk
BuildOption(conf):  --with-tclinclude=%{_includedir}
BuildOption(conf):  --enable-shared
BuildOption(build):  CFLAGS="%{optflags} -fPIC -pie -std=gnu89"
BuildOption(build):  SHLIB_LD="gcc -shared"
BuildOption(build):  pkglibdir=%{_libdir}/tcl/%{name}%{version}
BuildOption(install):  pkglibdir=%{_libdir}/tcl/%{name}%{version}

BuildRequires:  autoconf
BuildRequires:  pkgconfig(tcl)

%description
Expect is a tool for automating interactive applications like telnet, ftp, passwd,
and more. It is also useful for testing these applications.

%package        devel
Summary:        Header Files and C API Documentation for expect
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains header files and documentation needed for linking to expect
from compiled languages like C or C++.

%conf -p
autoreconf -fiv

%install -a
# remove cryptdir/decryptdir, as Linux has no crypt command (bug 6668).
rm -f %{buildroot}%{_bindir}/{cryptdir,decryptdir}
rm -f %{buildroot}%{_mandir}/man1/{cryptdir,decryptdir}.1*
rm -f %{buildroot}%{_bindir}/autopasswd

# Rename mkpasswd, which conflicts with the one from whois.
# https://bugzilla.redhat.com/show_bug.cgi?id=1649456
mv %{buildroot}%{_bindir}/mkpasswd %{buildroot}%{_bindir}/mkpasswd-expect
mv %{buildroot}%{_mandir}/man1/mkpasswd.1 %{buildroot}%{_mandir}/man1/mkpasswd-expect.1
sed -i 's/mkpasswd/mkpasswd-expect/g;s/MKPASSWD/MKPASSWD-EXPECT/g' %{buildroot}%{_mandir}/man1/mkpasswd-expect.1
sed -i 's/mkpasswd/mkpasswd-expect/g' %{buildroot}%{_bindir}/mkpasswd-expect

ln -s libexpect%{version}.so %{buildroot}%{_libdir}/libexpect.so

# TODO: Fix tests.
%check

%files
%doc ChangeLog HISTORY INSTALL FAQ NEWS README
%{_bindir}/*
%{_libdir}/tcl/*
%{_libdir}/lib*.so
%exclude %{_libdir}/libexpect.so
%{_mandir}/man1/*

%files devel
%{_libdir}/libexpect.so
%{_includedir}/*
%{_mandir}/man3/*

%changelog
%autochangelog
