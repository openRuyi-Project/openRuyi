# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           p11-kit
Version:        0.26.6
Release:        %autorelease
Summary:        Library and tools for working with PKCS#11 modules
License:        BSD-3-Clause
URL:            https://p11-glue.freedesktop.org/p11-kit.html
VCS:            git:https://github.com/p11-glue/p11-kit
#!RemoteAsset:  sha256:5fda95dc89964af32dbd8e01b139c166717cf96c4fee3d601bcd60bdb23d23c6
Source:         https://github.com/p11-glue/p11-kit/releases/download/%{version}/p11-kit-%{version}.tar.xz
BuildSystem:    meson

BuildOption(conf):  -Dtrust_paths=%{_sysconfdir}/pki/trust:%{_datadir}/pki/trust
BuildOption(conf):  -Dbash_completion=disabled
BuildOption(conf):  -Dgtk_doc=false
BuildOption(conf):  -Dman=false

BuildRequires:  meson
BuildRequires:  python3
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(libffi) >= 3.0.0
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(systemd)
BuildRequires:  pkgconfig(libtasn1)

%description
p11-kit provides a way to load and enumerate PKCS#11 modules, as well
as a standard configuration setup for installing PKCS#11 modules in
such a way that they're discoverable. This package contains the runtime
libraries, tools, and server components.

%package        devel
Summary:        Development files for the p11-kit library
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains the header files and pkg-config files needed to
develop applications that use p11-kit.

%install -a
install -d -m 755 %{buildroot}%{_sysconfdir}/pkcs11/modules
rm -rf %{buildroot}%{_datadir}/locale
rm -f %{buildroot}%{_sysconfdir}/pkcs11/pkcs11.conf.example

%files
%license COPYING
%dir %{_sysconfdir}/pkcs11
%dir %{_sysconfdir}/pkcs11/modules
%dir %{_libdir}/pkcs11
%dir %{_datadir}/p11-kit
%dir %{_datadir}/p11-kit/modules
%{_bindir}/p11-kit
%{_bindir}/trust
%{_datadir}/p11-kit/modules/p11-kit-trust.module
%{_libdir}/libp11-kit.so.*
%{_libdir}/p11-kit-proxy.so
%{_libdir}/pkcs11/p11-kit-client.so
%{_libdir}/pkcs11/p11-kit-trust.so
%dir %{_libexecdir}/p11-kit
%{_libexecdir}/p11-kit/*
%{_userunitdir}/p11-kit-server.service
%{_userunitdir}/p11-kit-server.socket
%{zsh_completions_dir}/_p11-kit
%{zsh_completions_dir}/_trust

%files devel
%{_includedir}/p11-kit-1/
%{_libdir}/libp11-kit.so
%{_libdir}/pkgconfig/p11-kit-1.pc

%changelog
%autochangelog
