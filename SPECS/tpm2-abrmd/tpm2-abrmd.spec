# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# LTO inlines internal libutil helpers and bypasses -Wl,--wrap= in cmocka unit tests.
%global _lto_cflags %{nil}

Name:           tpm2-abrmd
Version:        3.1.0
Release:        %autorelease
Summary:        TPM2 Access Broker and Resource Management Daemon
License:        BSD-2-Clause
URL:            https://github.com/tpm2-software/tpm2-abrmd
#!RemoteAsset:  sha256:6486df47871095bc6cd143355ec51582d53e53b68118818ff789a53be3b996a3
Source:         %{url}/releases/download/%{version}/tpm2-abrmd-%{version}.tar.gz
BuildSystem:    autotools

BuildOption(conf):  --disable-static
BuildOption(conf):  --with-dbuspolicydir=%{_datadir}/dbus-1/system.d
BuildOption(conf):  --with-systemdsystemunitdir=%{_unitdir}
BuildOption(conf):  --with-systemdpresetdir=%{_presetdir}
BuildOption(conf):  --enable-unit
BuildOption(conf):  --enable-integration

BuildRequires:  autoconf
BuildRequires:  autoconf-archive
BuildRequires:  automake
BuildRequires:  dbus-tools
BuildRequires:  iproute2
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  pkgconfig(cmocka)
BuildRequires:  pkgconfig(gio-unix-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(tss2-mu)
BuildRequires:  pkgconfig(tss2-rc)
BuildRequires:  pkgconfig(tss2-sys)
BuildRequires:  pkgconfig(tss2-tctildr)
BuildRequires:  swtpm
BuildRequires:  systemd-rpm-macros

Provides:       %{name}-libs = %{version}-%{release}

%{?systemd_requires}

%description
tpm2-abrmd is a system daemon implementing the TCG TPM2 Access Broker (TAB) and
Resource Manager (RM) specification. It arbitrates access to a TPM2 device over
D-Bus and provides a TCTI library for client applications.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains header files, shared library symlinks, and pkg-config
metadata required to develop applications using %{name}.

%conf -p
autoreconf -fiv

%post
%systemd_post tpm2-abrmd.service

%preun
%systemd_preun tpm2-abrmd.service

%postun
%systemd_postun_with_restart tpm2-abrmd.service

%files
%doc AUTHORS CHANGELOG.md README.md
%license LICENSE
%{_sbindir}/tpm2-abrmd
%{_libdir}/libtss2-tcti-tabrmd.so.0*
%{_datadir}/dbus-1/system.d/tpm2-abrmd.conf
%{_datadir}/dbus-1/system-services/com.intel.tss2.Tabrmd.service
%{_unitdir}/tpm2-abrmd.service
%{_presetdir}/tpm2-abrmd.preset
%{_mandir}/man7/tss2-tcti-tabrmd.7*
%{_mandir}/man8/tpm2-abrmd.8*

%files devel
%{_includedir}/tss2/tss2-tcti-tabrmd.h
%{_libdir}/libtss2-tcti-tabrmd.so
%{_libdir}/pkgconfig/tss2-tcti-tabrmd.pc
%{_mandir}/man3/Tss2_Tcti_Tabrmd_Init.3*

%changelog
%autochangelog
