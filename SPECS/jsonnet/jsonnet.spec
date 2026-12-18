# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jsonnet
Version:        0.22.0
Release:        %autorelease
Summary:        A data templating language based on JSON
License:        Apache-2.0 AND MIT AND CC0-1.0
URL:            https://github.com/google/jsonnet
#!RemoteAsset:  sha256:5914b9904d97efa662d919519cef1a14e4132bfddddaeed8b061b4a8af628f8d
Source0:        https://github.com/google/jsonnet/archive/refs/tags/v%{version}.tar.gz
Source1:        jsonnet.1
Source2:        jsonnetfmt.1
BuildSystem:    cmake

# Fix char32_t stream insertion in core/unicode_test.cpp under C++20+/GCC 16.
# Upstream commit: https://github.com/google/jsonnet/commit/2138da806eadb5679feeb54351bcc0c10add93cb
Patch0:         0001-chore-fix-cast-conformance-in-C-23.patch
# Use unsigned right-shift for left-shift overflow check to fix riscv64 regression test failure.
Patch2000:      2000-vm-use-unsigned-right-shift-for-left-shift-overflow.patch

BuildOption(conf):  -DBUILD_TESTS:BOOL=ON
BuildOption(conf):  -DUSE_SYSTEM_GTEST:BOOL=ON
BuildOption(conf):  -DBUILD_SHARED_BINARIES:BOOL=ON
BuildOption(conf):  -DBUILD_STATIC_LIBS:BOOL=OFF
BuildOption(conf):  -DUSE_SYSTEM_JSON:BOOL=ON

BuildRequires:  bash
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  nlohmann-json
BuildRequires:  pkgconfig(gmock)
BuildRequires:  pkgconfig(gtest)
BuildRequires:  pkgconfig(python3)
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(setuptools)
BuildRequires:  python3dist(wheel)

%description
A data templating language for app and tool developers based on JSON.

%package     -n python-%{name}
Summary:        %{name} Bindings for Python
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       python3-%{name} = %{version}-%{release}
%python_provide python3-%{name}

%description -n python-%{name}
Python bindings for the jsonnet data templating language.

%package        devel
Summary:        Development Headers for %{name}
License:        Apache-2.0
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Development headers for the jsonnet data templating language.

%generate_buildrequires -a
%pyproject_buildrequires

%build -a
# make python binding
%{__cp} %{_vpath_builddir}/libjsonnet*.so .
%pyproject_wheel

%install -a
%pyproject_install
# Remove stray top-level __init__.py and test script auto-discovered from python/ by setuptools.
rm -f '%{buildroot}%{python3_sitearch}/__init__.py' \
      '%{buildroot}%{python3_sitearch}/_jsonnet_test.py' \
      '%{buildroot}%{python3_sitearch}/__pycache__/__init__.'*.pyc \
      '%{buildroot}%{python3_sitearch}/__pycache__/_jsonnet_test.'*.pyc
%pyproject_save_files _jsonnet

install -d -m 755 '%{buildroot}%{_mandir}/man1'
install -t '%{buildroot}%{_mandir}/man1' -p -m 0644 '%{SOURCE1}' '%{SOURCE2}'

%check -a
# Verify the built Python binding imports and evaluates Jsonnet expressions.
PYTHONPATH='%{buildroot}%{python3_sitearch}' %{python3} -c 'import json, _jsonnet; assert json.loads(_jsonnet.evaluate_snippet("test", "{a: 1 + 2}")) == {"a": 3}'

%files
%doc README.md
%doc CONTRIBUTING
%doc doc
%doc examples
%license LICENSE
%{_bindir}/jsonnet
%{_bindir}/jsonnetfmt
%{_mandir}/man1/jsonnet.1*
%{_mandir}/man1/jsonnetfmt.1*
%{_libdir}/libjsonnet.so.*
%{_libdir}/libjsonnet++.so.*

%files devel
%{_includedir}/libjsonnet*
%{_libdir}/libjsonnet.so
%{_libdir}/libjsonnet++.so

%files -n python-%{name} -f %{pyproject_files}

%changelog
%autochangelog
