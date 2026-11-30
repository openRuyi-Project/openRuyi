# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname pytest-mock
%global pypi_name pytest_mock

Name:           python-%{srcname}
Version:        3.17.0
Release:        %autorelease
Summary:        Thin-wrapper around the mock package for easier use with pytest
License:        MIT
URL:            https://github.com/pytest-dev/pytest-mock
#!RemoteAsset:  sha256:e36576e0985e01027e999891e7a966c67822d40c89ef1b4c8b6e22737e3590b4
Source0:        https://files.pythonhosted.org/packages/source/p/%{srcname}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{pypi_name} +auto

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(pytest-asyncio)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
This plugin installs a mocker fixture which is a thin-wrapper
around the patching API provided by the mock package, but with the
benefit of not having to worry about undoing patches at the end of a test.
The mocker fixture has the same API as mock.patch, supporting the
same arguments.

%generate_buildrequires
%pyproject_buildrequires

%check -a
# Run upstream pytest-mock unit tests in norewrite mode; %%pyproject_install
# removes dist-info/RECORD needed by pytest to register pytest_mock.plugin
# for assertion rewriting.
%pytest --assert=plain

%files -f %{pyproject_files}
%doc README.rst

%changelog
%autochangelog
