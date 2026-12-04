# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: CHEN Xuan <chenxuan@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global pypi_name msgspec

Name:           python-%{pypi_name}
Version:        0.23.0
Release:        %autorelease
Summary:        Fast serialization and validation library
License:        BSD-3-Clause
URL:            https://msgspec.dev/
#!RemoteAsset:  sha256:a0d57d3ca7734542eb6861e72d974ab051e6cf73ea6b01b263f77170593362be
Source0:        https://files.pythonhosted.org/packages/source/m/%{pypi_name}/%{pypi_name}-%{version}.tar.gz
BuildSystem:    pyproject

BuildOption(install):  %{pypi_name}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3-devel
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(setuptools)
BuildRequires:  python3dist(wheel)

Provides:       python3-%{pypi_name} = %{version}-%{release}
Provides:       python3-%{pypi_name}%{?_isa} = %{version}-%{release}
%python_provide python3-%{pypi_name}

%description
A fast serialization and validation library, with builtin support for
JSON, MessagePack, YAML, and TOML.

%generate_buildrequires
%pyproject_buildrequires -g test-unit

%check -a
%pytest tests/unit

%files -f %{pyproject_files}
%doc README.md
%license LICENSE

%changelog
%autochangelog
