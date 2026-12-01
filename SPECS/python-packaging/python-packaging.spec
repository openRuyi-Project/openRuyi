# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname packaging

%global flavor @BUILD_FLAVOR@%{nil}
# Set this to 1 to bootstrap.
# This mode is needed, because python3-rpm-generators need packaging
%if "%{flavor}" == "bootstrap"
%bcond bootstrap 1
%else
%bcond bootstrap 0
%endif


%if %{with bootstrap}
Name:           python-%{srcname}-bootstrap
%else
Name:           python-%{srcname}
%endif
Version:        26.4
Release:        %autorelease
Summary:        Core utilities for Python packages
License:        BSD-2-Clause OR Apache-2.0
URL:            https://github.com/pypa/packaging
#!RemoteAsset:  sha256:3b2c03aa67b871127125250e0bebdfb25488cffca0bc1f3477646ff9ecf868af
Source:         %{url}/archive/%{version}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  pyproject-rpm-macros
BuildRequires:  unzip
%if %{with bootstrap}
BuildRequires:  python3-bootstrap-devel
BuildRequires:  python-flit-core-bootstrap
%else
BuildRequires:  python-srpm-macros
BuildRequires:  python3-rpm-generators
%endif

%if %{with bootstrap}
Provides:       python3dist(packaging) = %{version}-%{release}
Provides:       python%{python3_version}dist(packaging) = %{version}-%{release}
Requires:       python(abi) = %{python3_version}
%else
Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}
%endif

%description
python-packaging provides core utilities for Python packages like utilities for
dealing with versions, specifiers, markers etc.

%prep
%autosetup -p1 -n %{srcname}-%{version}

%if %{without bootstrap}
%generate_buildrequires
echo "python3-devel >= %{__default_python3_version}"
echo "python%{__default_python3_version}dist(flit-core)"
echo "python%{__default_python3_version}dist(pip)"
%pyproject_buildrequires -r
%endif

%build
%if %{with bootstrap}
%{python3} -m flit_core.wheel
%else
%pyproject_wheel
%endif

%install
%if %{with bootstrap}
mkdir -p %{buildroot}%{python3_sitelib}
unzip dist/packaging-%{version}-py3-none-any.whl -d %{buildroot}%{python3_sitelib} -x packaging-%{version}.dist-info/RECORD
echo '%{python3_sitelib}/packaging*' > %{pyproject_files}
%else
%pyproject_install
%pyproject_save_files %{srcname}
%endif

%files -f %{pyproject_files}
%doc README.rst CHANGELOG.rst CONTRIBUTING.rst
%license LICENSE LICENSE.APACHE LICENSE.BSD

%changelog
%autochangelog
