# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond extstore        1
%bcond seccomp         1
%bcond sasl            0
%bcond sasl_pwdb       0
%bcond dtrace          0

Name:           memcached
Version:        1.6.47
Release:        %autorelease
Summary:        In-memory caching service
License:        BSD-3-Clause
URL:            https://memcached.org/
VCS:            git:https://github.com/memcached/memcached.git
#!RemoteAsset:  sha256:1a8ecf423b528147f8fb7a1ef36228e09e705ca58f8f8aa2efc09e7d43b5b13e
Source:         https://memcached.org/files/memcached-%{version}.tar.gz
BuildSystem:    autotools

%if %{with extstore}
BuildOption(conf):  --enable-extstore
%endif
%if %{with seccomp}
BuildOption(conf):  --enable-seccomp
%endif
%if %{with sasl}
BuildOption(conf):  --enable-sasl
%endif
%if %{with sasl_pwdb}
BuildOption(conf):  --enable-sasl-pwdb
%endif
%if %{with dtrace}
BuildOption(conf):  --enable-dtrace
%endif

BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(libevent)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  autoconf
BuildRequires:  automake
%if %{with seccomp}
BuildRequires:  pkgconfig(libseccomp)
%endif
%if %{with sasl} || %{with sasl_pwdb}
BuildRequires:  pkgconfig(libsasl2)
%endif

# memcached-tool is a Perl script that loads URI::Escape.
Requires:       perl(URI::Escape)

%description
Memcached is an in-memory key-value store.  It has a small
and generic API, and was originally intended for use with dynamic web
applications.

%install -a
rm -f %{buildroot}/%{_bindir}/memcached-debug
install -Dp -m0755 scripts/memcached-tool %{buildroot}%{_bindir}/memcached-tool
# pid directory
mkdir -p %{buildroot}/%{_localstatedir}/run/%{name}

%files
%license COPYING
%{_bindir}/memcached-tool
%{_bindir}/memcached
%{_includedir}/memcached/*.h
%{_mandir}/man1/*.1*
%doc AUTHORS ChangeLog COPYING NEWS README.md doc/CONTRIBUTORS doc/*.txt
%dir %attr(750,nobody,nobody) %{_localstatedir}/run/memcached

%changelog
%autochangelog
