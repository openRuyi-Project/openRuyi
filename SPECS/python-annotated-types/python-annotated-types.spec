# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Suyun <ziyu.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname annotated-types
%global pypi_name annotated_types

Name:           python-%{srcname}
Version:        0.8.0
Release:        %autorelease
Summary:        Reusable constraint types to use with typing
License:        MIT
URL:            https://github.com/annotated-types/annotated-types
#!RemoteAsset:  sha256:13b2beaad985e05e2d6407ee4c4f35590b11f8d693a258a561055cac8f64cab7
Source0:        https://files.pythonhosted.org/packages/source/a/%{pypi_name}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  %{pypi_name}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(hatchling)
BuildRequires:  python3dist(pip)

%description
Reusable constraints for Python type annotations.

# Keep the installed RPM name used by existing pydantic dependencies.
%package     -n python-%{pypi_name}
Summary:        Reusable constraint types to use with typing
Provides:       python3-%{pypi_name} = %{version}-%{release}
Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{pypi_name}

%description -n python-%{pypi_name}
This package provides metadata objects which can be used to represent common constraints such as upper and lower bounds on scalar values and collection sizes, a Predicate marker for runtime checks, and descriptions of how we intend these metadata to be interpreted. In some cases, we also note alternative representations which do not require this package.

%generate_buildrequires
%pyproject_buildrequires

%files -n python-%{pypi_name} -f %{pyproject_files}
%doc README.md
%license LICENSE

%changelog
%autochangelog
