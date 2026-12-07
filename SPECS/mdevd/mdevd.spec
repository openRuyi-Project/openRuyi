# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: avrovadonz2026 <jinyuan.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           mdevd
Version:        0.1.8.2
Release:        %autorelease
Summary:        A mdev-compatible Linux hotplug manager daemon
License:        ISC
URL:            https://skarnet.org/software/mdevd/
VCS:            git:https://github.com/skarnet/mdevd
#!RemoteAsset:  sha256:ce1ae0149b6a57a34f608218fd6181aa6aa68135cac2f4d931b5b417b072e244
Source0:        %{url}/mdevd-%{version}.tar.gz
BuildSystem:    autotools

BuildOption(conf):  --with-pkgconfig
BuildOption(conf):  --with-sysdeps=%{_libdir}/skalibs/sysdeps
BuildOption(conf):  --disable-allstatic

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(libskarnet) >= 2.15.0.0

%description
mdevd is a small daemon managing Linux kernel hotplug events, similarly
to udevd. It is designed as a drop-in replacement for BusyBox mdev that
listens on netlink instead of forking a new process for every event.

%install -a
# Upstream always installs a generated config header even though mdevd
# does not expose a public development interface.
rm -rf %{buildroot}%{_includedir}/%{name}

%check
# No upstream test target is provided.

%files
%license COPYING
%doc AUTHORS CONTRIBUTING DCO INSTALL NEWS README
%doc doc/*.html
%doc examples/
%doc src/mdevd/PARSING.txt
%{_bindir}/mdevd
%{_bindir}/mdevd-coldplug

%changelog
%autochangelog
