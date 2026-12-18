# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname decorator

Name:           python-%{srcname}
Version:        5.3.2
Release:        %autorelease
Summary:        Python module to simplify usage of decorators
License:        BSD-2-Clause
URL:            https://pypi.org/project/decorator/
VCS:            git:https://github.com/micheles/decorator
#!RemoteAsset:  sha256:d9883f1b8259e3bfc42565d0bc6fdc760012008552aa449f75efd2d48319b82b
Source0:        https://files.pythonhosted.org/packages/source/d/%{srcname}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname} +auto

BuildRequires:  pkgconfig(python3)
BuildRequires:  pyproject-rpm-macros

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
The aim of the decorator module is to simplify the usage of decorators
for the average programmer, and to popularize decorators usage giving examples
of useful decorators, such as memoize, tracing, redirecting_stdout, locked,
etc.  The core of this module is a decorator factory.

%generate_buildrequires
%pyproject_buildrequires

%check -a
# Run upstream unit tests
%{py3_test_envvars} %{python3} -m unittest tests/test.py

%files -f %{pyproject_files}
%doc README.rst CHANGES.md
%license LICENSE.txt

%changelog
%autochangelog
