# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           wireshark
Version:        4.6.10
Release:        %autorelease
Summary:        Network protocol analyzer
License:        GPL-2.0-or-later
URL:            https://www.wireshark.org
#!RemoteAsset:  sha256:c271e8d2569fe170bddcf7434fbee8fa20781ecade9e9d6173f00c2215c9061b
Source0:        https://github.com/wireshark/wireshark/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildSystem:    cmake

BuildOption(conf):  -GNinja
BuildOption(conf):  -DCMAKE_INSTALL_LIBEXECDIR=%{_libexecdir}
BuildOption(conf):  -DCMAKE_INSTALL_RPATH=
BuildOption(conf):  -DBUILD_wireshark=ON
BuildOption(conf):  -DENABLE_SMI=OFF
BuildOption(conf):  -DENABLE_SBC=OFF
BuildOption(conf):  -DENABLE_SPANDSP=OFF
BuildOption(conf):  -DENABLE_BCG729=OFF
BuildOption(conf):  -DENABLE_AMRNB=OFF
BuildOption(conf):  -DENABLE_AMRWB=OFF
BuildOption(conf):  -DENABLE_ILBC=OFF
BuildOption(conf):  -DENABLE_LUA=ON

BuildRequires:  cmake
BuildRequires:  ninja
BuildRequires:  flex
BuildRequires:  perl
BuildRequires:  python3
BuildRequires:  python3-pytest
BuildRequires:  python3-pytest-xdist
BuildRequires:  pkgconfig(libbrotlidec)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gnutls)
BuildRequires:  pkgconfig(krb5)
BuildRequires:  pkgconfig(libcap)
BuildRequires:  pkgconfig(libcares)
BuildRequires:  pkgconfig(libgcrypt)
BuildRequires:  pkgconfig(lua)
BuildRequires:  pkgconfig(liblz4)
BuildRequires:  pkgconfig(libmaxminddb)
BuildRequires:  pkgconfig(libnghttp2)
BuildRequires:  pkgconfig(libnghttp3)
BuildRequires:  pkgconfig(libnl-3.0)
BuildRequires:  pkgconfig(libnl-genl-3.0)
BuildRequires:  pkgconfig(libpcap)
BuildRequires:  pkgconfig(libpcre2-8)
BuildRequires:  pkgconfig(libssh)
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(libxxhash)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(minizip)
BuildRequires:  pkgconfig(opus)
BuildRequires:  pkgconfig(snappy)
BuildRequires:  pkgconfig(speexdsp)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  qt6-qt5compat-devel
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  qt6-linguist
BuildRequires:  qt6-qtmultimedia-devel

# The Linux wireless helper button launches this executable.
Requires:       NetworkManager

%description
Wireshark inspects network traffic and capture files using a graphical
interface or command-line tools. It includes capture, filtering, decoding
and packet-file conversion utilities.

%package        devel
Summary:        Development files for Wireshark
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains headers and build metadata for Wireshark plugins.

%install -a
# Upstream excludes the SDK from the default installation component.
DESTDIR=%{buildroot} cmake --install %{_vpath_builddir} --component Development
rm -f %{buildroot}%{_docdir}/%{name}/COPYING

%check
cmake --build %{_vpath_builddir} --target test-programs
# OBS has neither capture privileges nor a graphical display. Run the
# remaining offline protocol, file-format and command-line test suites.
python3 -m pytest --disable-capture --disable-gui \
    --program-path=%{_vpath_builddir}/run test

%files
%doc AUTHORS README.md
%doc %{_docdir}/%{name}/README.xml-output
%doc %{_docdir}/%{name}/pdml2html.xsl
%doc %{_docdir}/%{name}/ws.css
%license COPYING
%{_bindir}/*
%{_libdir}/lib*.so.*
%{_libdir}/wireshark
%{_libexecdir}/wireshark
%{_datadir}/wireshark
%{_datadir}/applications/org.wireshark.Wireshark.desktop
%{_datadir}/metainfo/org.wireshark.Wireshark.metainfo.xml
%{_datadir}/icons/hicolor/*/apps/*
%{_datadir}/icons/hicolor/*/mimetypes/*
%{_datadir}/mime/packages/org.wireshark.Wireshark.xml

%files devel
%{_includedir}/wireshark
%{_libdir}/lib*.so
%{_libdir}/pkgconfig/wireshark.pc
%{_libdir}/cmake/wireshark

%changelog
%autochangelog
