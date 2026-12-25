# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Kimmy <yucheng.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname pytest-rerunfailures
%global pypi_name pytest_rerunfailures

Name:           python-%{srcname}
Version:        16.7
Release:        %autorelease
Summary:        Re-run flaky pytest failures
License:        MPL-2.0
URL:            https://github.com/pytest-dev/pytest-rerunfailures
VCS:            git:https://github.com/pytest-dev/pytest-rerunfailures.git
#!RemoteAsset:  sha256:6956ddfb65ca1d07e7e3d99e2c5359d82300f4cb062e6049563bd2c106f72d5c
Source0:        https://files.pythonhosted.org/packages/source/p/%{srcname}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l pytest_rerunfailures

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(setuptools) >= 40

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
pytest-rerunfailures is a pytest plugin that re-runs failed tests to reduce
noise from flaky failures.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README.rst CHANGES.rst
%license LICENSE

%changelog
%autochangelog
