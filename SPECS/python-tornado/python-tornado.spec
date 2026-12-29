# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname tornado

Name:           python-%{srcname}
Version:        6.6.2
Release:        %autorelease
Summary:        Scalable, non-blocking web server and tools
License:        Apache-2.0
URL:            https://github.com/tornadoweb/tornado
#!RemoteAsset:  sha256:1e33a35c0c4add27f741305ba03a8730db5d15d2198c7bb85101843822bd1595
Source0:        https://files.pythonhosted.org/packages/source/t/%{srcname}/%{srcname}-%{version}.tar.gz
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname}
# The Twisted and c-ares adapters import the optional twisted and pycares packages.
BuildOption(check):  -e tornado.platform.twisted -e tornado.platform.caresresolver

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(pytest)
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(wheel)
BuildRequires:  python3dist(setuptools)
BuildRequires:  python3dist(pycurl)

Provides:       python3-%{srcname} = %{version}-%{release}
Provides:       python3-%{srcname}%{?_isa} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
Tornado is an open source version of the scalable, non-blocking web
server and tools.

The framework is distinct from most mainstream web server frameworks
(and certainly most Python frameworks) because it is non-blocking and
reasonably fast. Because it is non-blocking and uses epoll, it can
handle thousands of simultaneous standing connections, which means it is
ideal for real-time web services.

%generate_buildrequires
%pyproject_buildrequires

%check -a
# Use Tornado's test runner to exercise its HTTP and event-loop implementations.
%ifarch riscv64
# autoreload_test hardcodes a 4s subprocess polling timeout that fails on slower riscv64 builders.
ASYNC_TEST_TIMEOUT=60 %{__python3} -m tornado.test $(%{__python3} -c "from tornado.test.runtests import TEST_MODULES; print(' '.join(m for m in TEST_MODULES if m != 'tornado.test.autoreload_test'))")
%else
ASYNC_TEST_TIMEOUT=60 %{__python3} -m tornado.test
%endif

%files -f %{pyproject_files}
%doc README.rst

%changelog
%autochangelog
