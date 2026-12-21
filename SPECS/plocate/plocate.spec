# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jchzhou <zhoujiacheng@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           plocate
Version:        1.1.25
Release:        %autorelease
Summary:        Much faster locate implementation based on posting lists
License:        GPL-2.0-or-later AND GPL-2.0-only
URL:            https://plocate.sesse.net/
# Upstream cgit instance is IPv6-only
VCS:            git:https://git.sesse.net/?p=plocate
#!RemoteAsset:  sha256:68c1d5fbb11864403ae39c1a5937f13afd80b03e68041368831ef58cb613578e
Source0:        https://plocate.sesse.net/download/plocate-%{version}.tar.gz
Source1:        plocate.sysusers
BuildSystem:    meson

BuildOption(conf):  -Dsystemunitdir=%{_unitdir}

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(liburing)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  systemd-rpm-macros

%description
plocate is a locate(1) based on posting lists, completely replacing
mlocate with a much faster and smaller index. It uses io_uring for
asynchronous I/O where available and supports most mlocate options.

%install -a
mkdir -p %{buildroot}%{_sysusersdir}
install -m 644 %{SOURCE1} %{buildroot}%{_sysusersdir}/%{name}.conf

%pre
%sysusers_create_package %{name} %{SOURCE1}

%post
%systemd_post plocate-updatedb.service plocate-updatedb.timer

%preun
%systemd_preun plocate-updatedb.service plocate-updatedb.timer

%postun
%systemd_postun plocate-updatedb.service plocate-updatedb.timer

%files
%doc NEWS README
%license COPYING
%{_bindir}/plocate
%{_sbindir}/plocate-build
%{_sbindir}/updatedb
%{_mandir}/man1/plocate.1*
%{_mandir}/man5/updatedb.conf.5*
%{_mandir}/man8/plocate-build.8*
%{_mandir}/man8/updatedb.8*
%{_sysusersdir}/%{name}.conf
%{_unitdir}/plocate-updatedb.service
%{_unitdir}/plocate-updatedb.timer
%dir %attr(0750,root,plocate) %{_localstatedir}/lib/%{name}
%{_localstatedir}/lib/%{name}/CACHEDIR.TAG
%ghost %attr(0640,root,plocate) %{_localstatedir}/lib/%{name}/%{name}.db

%changelog
%autochangelog
