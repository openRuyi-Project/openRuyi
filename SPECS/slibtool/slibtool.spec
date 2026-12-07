# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Avoid #!/dev/null shebang in ltmain.sh been auto-generated as requires
%define __requires_exclude ^/dev/null$

Name:           slibtool
Version:        0.7.4
Release:        %autorelease
Summary:        A skinny libtool implementation, written in C
License:        MIT
URL:            http://git.midipix.org/cgit.cgi/slibtool
VCS:            git:https://git.midipix.org/slibtool
#!RemoteAsset:  sha256:2e7a4ae528c49c82743ae91260d3fa24bee3d91d9a87066e3491a24ba745a948
Source0:        https://midipix.org/dl/slibtool/%{name}-%{version}.tar.xz
BuildSystem:    autotools

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  m4

%description
'slibtool' is an independent reimplementation of the widely used libtool,
written in C. It is designed to be a clean, fast, easy-to-use
libtool drop-in replacement. Being a compiled binary, building a package
with 'slibtool' is often faster than with its script-based counterpart.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package provides files necessary for developing applications
that use functionality provided by slibtool.

%conf
# --disable-silent-rules: unsupported config argument.
./configure \
    --prefix=%{_prefix} \
    --libdir=%{_libdir} \
    --bindir=%{_bindir} \
    --sbindir=%{_sbindir} \
    --includedir=%{_includedir} \
    --datadir=%{_datadir} \
    --mandir=%{_mandir} \
    --enable-shared \
    --all-shared \
    --disable-static

# No tests.
%check
:

%files
%license COPYING.SLIBTOOL
%doc README NEWS THANKS CONTRIB
%{_bindir}/*
%{_libdir}/lib*.so*

%files devel
%{_libdir}/lib*.so
%{_includedir}/slibtool/
%{_libdir}/pkgconfig/slibtool.pc
%{_datadir}/slibtool/

%changelog
%autochangelog
