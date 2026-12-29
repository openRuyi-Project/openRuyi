# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname marisa-trie
%global pypi_name marisa_trie

Name:           python-%{srcname}
Version:        1.4.2
Release:        %autorelease
Summary:        Static memory-efficient Trie-like structures for Python
License:        MIT AND (BSD-2-Clause OR LGPL-2.1-or-later)
URL:            https://github.com/pytries/marisa-trie
#!RemoteAsset:  sha256:036bea00b28251e9842d91c3cd1a065038b3cd2c499a65c4201c454388d2eb5f
Source0:        https://files.pythonhosted.org/packages/source/m/%{srcname}/%{pypi_name}-%{version}.tar.gz
BuildSystem:    pyproject

BuildOption(install):  -l %{pypi_name}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(setuptools)
BuildRequires:  python3dist(wheel)
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(cython)
BuildRequires:  gcc-c++
BuildRequires:  python3dist(pytest)
BuildRequires:  python3dist(hypothesis)

Provides:       python3-%{srcname} = %{version}-%{release}
Provides:       python3-%{srcname}%{?_isa} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
Static memory-efficient Trie-like structures for Python (based on marisa-trie C++ library).

String data in a MARISA-trie may take up to 50x-100x less space than in a standard
Python dict; the raw lookup speed is comparable; trie also provides fast advanced
methods like prefix search.

%generate_buildrequires
%pyproject_buildrequires

%check -a
# Run upstream pytest suite; skip test_packaging.py because python-readme-renderer is not packaged.
%pytest --ignore=tests/test_packaging.py

%files -f %{pyproject_files}
%doc README.rst
%license LICENSE

%changelog
%autochangelog
