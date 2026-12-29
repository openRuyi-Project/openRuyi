# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname urllib3

Name:           python-%{srcname}
Version:        2.8.1
Release:        %autorelease
Summary:        HTTP library with thread-safe connection pooling
License:        MIT
URL:            https://urllib3.readthedocs.io/
#!RemoteAsset:  sha256:e7d3300530d62cdca7358781619e2d9ec169098e948ec0a2c5bef45b652f6b95
Source0:        https://files.pythonhosted.org/packages/source/u/%{srcname}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname} +auto
# No module named 'js'
BuildOption(check):  -e urllib3.contrib.emscripten
BuildOption(check):  -e 'urllib3.contrib.emscripten.*'
# No module named 'socks'
BuildOption(check):  -e urllib3.contrib.socks

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(pytest)
# For tests
BuildRequires:  python3dist(pyopenssl)
BuildRequires:  python3dist(h2)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
Urllib3 supports features left out of urllib and urllib2 libraries.  It
can reuse the same socket connection for multiple requests, it can POST files,
supports url redirection and retries, and also gzip and deflate decoding.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README*

%changelog
%autochangelog
