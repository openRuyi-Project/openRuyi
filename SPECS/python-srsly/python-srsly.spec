# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: purofle <yuguo.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname srsly

Name:           python-%{srcname}
# When upgrading to > 3, check python-spacy first. - 251
Version:        2.5.6
Release:        %autorelease
Summary:        Modern high-performance serialization utilities for Python
License:        MIT
URL:            https://github.com/explosion/srsly
#!RemoteAsset:  sha256:8f7cbc9b24bf39ca17ee5cd50d9ebfe9adaa5f00b11457358c551730fe165160
Source0:        https://files.pythonhosted.org/packages/source/s/%{srcname}/%{srcname}-%{version}.tar.gz
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname}
# Needs additional dependencies
# ModuleNotFoundError: No module named 'srsly.cloudpickle.compat'
BuildOption(check):  -e "srsly.tests.*"
# No module named '_ruamel_yaml'
BuildOption(check):  -e srsly.ruamel_yaml.cyaml

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(setuptools)
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(wheel)
BuildRequires:  python3dist(cython)
BuildRequires:  python3dist(pytest)
BuildRequires:  python3dist(ruamel-yaml)
BuildRequires:  python3dist(psutil)
BuildRequires:  python3dist(numpy)
BuildRequires:  python3dist(catalogue)

Provides:       python3-%{srcname} = %{version}-%{release}
Provides:       python3-%{srcname}%{?_isa} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
This package bundles some of the best Python serialization
libraries into one standalone package, with a high-level API
that makes it easy to write code that's correct across platforms
and Pythons. This allows us to provide all the serialization utilities
we need in a single binary wheel. Currently supports JSON, JSONL,
MessagePack, Pickle and YAML.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README.md
%license LICENSE

%changelog
%autochangelog
