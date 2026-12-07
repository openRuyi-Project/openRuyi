# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Xuhai Chang <xuhai.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           libyaml
Version:        0.2.7
Release:        %autorelease
Summary:        A YAML parser and emitter written in C
License:        MIT
URL:            https://pyyaml.org/wiki/LibYAML
VCS:            git:https://github.com/yaml/libyaml
#!RemoteAsset:  sha256:0c39256b8be0fc689f5c7bfdea1bc9f3fb1fd648468fd3cc6fd375e09ffb6f13
Source:         https://github.com/yaml/libyaml/releases/download/%{version}/yaml-%{version}.tar.gz
BuildSystem:    autotools

BuildOption(conf):  --disable-static

BuildRequires:  pkgconfig

%description
A YAML parser and emitter written in C

%package        devel
Summary:        Development files for libyaml
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package holds the development files for libyaml,
a YAML parser and emitter written in C.

%prep
%autosetup -n yaml-%{version}

%files
%{_libdir}/libyaml-0.so.2
%{_libdir}/libyaml-0.so.2.0.*

%files devel
%{_includedir}/yaml.h
%{_libdir}/libyaml.so
%{_libdir}/pkgconfig/yaml-0.1.pc

%changelog
%autochangelog
