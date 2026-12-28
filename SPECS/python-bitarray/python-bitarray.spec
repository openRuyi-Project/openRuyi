# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jvle <keke.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname bitarray

Name:           python-%{srcname}
Version:        3.11.0
Release:        %autorelease
Summary:        Efficient arrays of booleans for Python
License:        PSF-2.0
URL:            https://github.com/ilanschnell/bitarray
#!RemoteAsset:  sha256:bf19437ec00ec3d40aef82eaeedc14cf4000be9b635c4f5049796506e6630dd8
Source0:        https://files.pythonhosted.org/packages/source/b/%{srcname}/%{srcname}-%{version}.tar.gz
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname}
# The stress test asserts Py_GIL_DISABLED at import time.
BuildOption(check):  -e bitarray.test_free_threading

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(pip) >= 19
BuildRequires:  python3dist(setuptools) >= 42

Provides:       python3-%{srcname} = %{version}-%{release}
Provides:       python3-%{srcname}%{?_isa} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
bitarray provides an object type which efficiently represents an array of booleans.

%generate_buildrequires
%pyproject_buildrequires

%check -a
# The upstream suite includes the free-threading tests only on a GIL-disabled build.
PYTHONPATH=%{buildroot}%{python3_sitearch} %{__python3} -sP -c 'import bitarray; raise SystemExit(not bitarray.test().wasSuccessful())'

%files -f %{pyproject_files}
%license LICENSE
%doc README.rst

%changelog
%autochangelog
