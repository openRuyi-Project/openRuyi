# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Xuhai Chang <xuhai.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname curl-cffi
%global pypi_name curl_cffi

Name:           python-curl-cffi
Version:        0.16.3
Release:        %autorelease
Summary:        Python binding for curl-impersonate fork via cffi
License:        MIT
URL:            https://github.com/lexiforest/curl_cffi
#!RemoteAsset:  sha256:d15d0c2a35f2d75bec430c28946c2a833f421c85773bdb0795182cc5c515665b
Source:         https://files.pythonhosted.org/packages/source/c/%{pypi_name}/%{pypi_name}-%{version}.tar.gz
# it is arch specific since it depends on C FFI lib
BuildSystem:    pyproject

BuildOption(install):  -l %{pypi_name}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  curl-impersonate-chrome
BuildRequires:  python3dist(cffi)
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(setuptools)
BuildRequires:  python3dist(wheel)
BuildRequires:  python3dist(certifi)

Provides:       python3-curl-cffi = %{version}-%{release}
Provides:       python3-curl-cffi%{?_isa} = %{version}-%{release}
%python_provide python3-curl-cffi

Requires:       curl-impersonate-chrome

%description
%{summary}

%prep -a
# Use the distribution library name for both discovery and linking.
sed -i -e 's/"libcurl-impersonate.so"/"libcurl-impersonate-chrome.so"/' \
       -e 's/return \["curl-impersonate"\]/return ["curl-impersonate-chrome"]/' scripts/build.py

%generate_buildrequires
export IMPERSONATE_BUILD_DIR=%{_libdir}
export IMPERSONATE_LINK_TYPE=dynamic
%pyproject_buildrequires

%build -p
export IMPERSONATE_BUILD_DIR=%{_libdir}
export IMPERSONATE_LINK_TYPE=dynamic

%files -f %{pyproject_files}
%doc README.md
%{_bindir}/curl-cffi

%changelog
%autochangelog
