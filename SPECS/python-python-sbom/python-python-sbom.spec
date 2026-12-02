# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname python-sbom
%global pypi_name python_sbom

Name:           python-%{srcname}
Version:        0.5.0
Release:        %autorelease
Summary:        SBOMs for Python distributions: write PEP 770 CycloneDX SBOMs into wheels.
License:        MIT
URL:            https://github.com/tox-dev/python-sbom
#!RemoteAsset:  sha256:fc7b2c46fa40f52e587ac59cada775e83dcac231fafa90b7a71c3554527ddfb6
Source0:        https://files.pythonhosted.org/packages/source/p/%{srcname}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l python_sbom

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
This module writes a CycloneDX SBOM into every wheel you build, where PEP 770 (a Python Enhancement Proposal)
tells installers to keep it. The SBOM records your project, the runtime dependencies it declares,
any wheels it bundles, and the build toolchain, and a rebuild with the same inputs reproduces it
byte for byte.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README.md
%license LICENSE
%{_bindir}/python-sbom

%changelog
%autochangelog
