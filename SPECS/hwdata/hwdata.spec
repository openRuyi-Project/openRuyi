# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: jchzhou <zhoujiacheng@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hwdata
Version:        0.413
Release:        %autorelease
Summary:        Hardware identification and configuration data
License:        GPL-2.0-or-later
URL:            https://github.com/vcrhonek/hwdata
#!RemoteAsset:  sha256:5a71ab7a48c668ef912fcfdbec046949087019f8dd7fb967445d36fbeb778350
Source0:        https://github.com/vcrhonek/hwdata/archive/v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    autotools

BuildOption(install):  libdir=%{_libdir}

BuildRequires:  make

%description
hwdata contains various hardware identification and configuration data,
such as the pci.ids and usb.ids databases.

# we skip testing of hwdata because the test relies on pciutils,
# but pciutils in turn depends on hwdata.
%check

%files
%license COPYING
%doc LICENSE
%dir %{_datadir}/hwdata
%{_prefix}/lib/modprobe.d/dist-blacklist.conf
%{_datadir}/hwdata/*
%{_datadir}/pkgconfig/hwdata.pc

%changelog
%autochangelog
