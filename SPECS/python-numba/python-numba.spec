# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: zhangjinqiang <jinqiang.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname numba

Name:           python-%{srcname}
# See min_llvmlite_version & max_llvmlite_version in numba/setup.py
# for the version of python-llvmlite that is compatible with - 251
Version:        0.68.1
Release:        %autorelease
Summary:        NumPy-aware dynamic Python compiler using LLVM
License:        BSD-2-Clause
URL:            https://numba.pydata.org/
VCS:            git:https://github.com/numba/numba.git
#!RemoteAsset:  sha256:9de461812470173a14eeb7e0bbd27c897dffe835402a33861166842fc5f6ea57
Source0:        https://files.pythonhosted.org/packages/source/n/%{srcname}/%{srcname}-%{version}.tar.gz
BuildSystem:    pyproject

BuildOption(install):  -l numba
# missing CUDA
BuildOption(check):  -e 'numba.cuda.tests*'
# No module named '_gdb'
BuildOption(check):  -e 'numba.misc.gdb_print_extension'
# No module named 'source_module'
BuildOption(check):  -e 'numba.tests.pycc_distutils_usecase.setup_distutils'
BuildOption(check):  -e 'numba.tests.pycc_distutils_usecase.setup_setuptools'
# No module named 'nested'
BuildOption(check):  -e 'numba.tests.pycc_distutils_usecase.setup_distutils_nested'
BuildOption(check):  -e 'numba.tests.pycc_distutils_usecase.setup_setuptools_nested'
# ipykernel >= 7 no longer ships ipykernel.tests.
BuildOption(check):  -e 'numba.testing.notebook'

BuildRequires:  pkgconfig(python3)
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3dist(ipykernel)
BuildRequires:  python3dist(llvmlite)
BuildRequires:  python3dist(nbformat)
BuildRequires:  python3dist(numpy)
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(pygments)
BuildRequires:  python3dist(setuptools)

Provides:       python3-%{srcname} = %{version}-%{release}
Provides:       python3-%{srcname}%{?_isa} = %{version}-%{release}
%python_provide python3-%{srcname}

%patchlist
# Fix test on systems without an unversioned python command
2000-tests-use-python3-for-test_nonsense_gdb_binary.patch
# https://github.com/felixonmars/archriscv-packages/tree/master/python-numba
2001-riscv-target-features.patch
2002-fix-cmath-nan-sign.patch
2003-fix-aot-linking.patch
2004-increase-parfors-timeout.patch

%description
Numba is an open source JIT compiler that translates a subset of Python and
NumPy code into fast machine code using LLVM.

%generate_buildrequires
%pyproject_buildrequires

%check -a
cd %{_tmppath}
export PYTHONPATH=%{buildroot}%{python3_sitearch}:%{buildroot}%{python3_sitelib}
%python3 -m numba.runtests -m 4 -v

%files -f %{pyproject_files}
%doc CHANGE_LOG
%doc README.rst
%license LICENSE
%license LICENSES.third-party
%exclude %{python3_sitearch}/%{srcname}/tests/__pycache__/*.nbc
%exclude %{python3_sitearch}/%{srcname}/tests/__pycache__/*.nbi
%exclude %{python3_sitearch}/%{srcname}/tests/npyufunc/__pycache__/*.nbc
%exclude %{python3_sitearch}/%{srcname}/tests/npyufunc/__pycache__/*.nbi
%{_bindir}/numba

%changelog
%autochangelog
