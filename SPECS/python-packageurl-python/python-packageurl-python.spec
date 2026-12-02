# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname packageurl-python
%global pypi_name packageurl_python

Name:           python-%{srcname}
Version:        0.17.6
Release:        %autorelease
Summary:        A purl aka. Package URL parser and builder
License:        MIT
URL:            https://github.com/package-url/packageurl-python
#!RemoteAsset:  sha256:1252ce3a102372ca6f86eb968e16f9014c4ba511c5c37d95a7f023e2ca6e5c25
Source0:        https://files.pythonhosted.org/packages/source/p/%{srcname}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  packageurl
# ModuleNotFoundError: No module named 'django_filters'
BuildOption(check):  -e 'packageurl.contrib.django.filters'
# Needs to configure Django settings before importing models
BuildOption(check):  -e 'packageurl.contrib.django.models'

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
# For tests
BuildRequires:  python3dist(sqlalchemy)
BuildRequires:  python3dist(django)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
Python library to parse and build "purl" aka. Package URLs.
See https://github.com/package-url/purl-spec for details.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc CHANGELOG.rst CONTRIBUTING.rst README.rst
%license mit.LICENSE

%changelog
%autochangelog
