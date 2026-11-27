# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Download directories omit the fourth (micro) version component.
%global libo_version 26.8.2

# LibreOffice installs private libraries outside the system linker path.
# Exclude them from global Provides and internal DT_NEEDED Requires.
%global __provides_exclude_from ^%{_libdir}/libreoffice/program/.*[.]so([.].*)?$
%global _lo_privlibs lib.+lo
%global _lo_privlibs %{_lo_privlibs}|libcomphelper|libi18nlangtag|libi18nutil|libucbhelper
%global _lo_privlibs %{_lo_privlibs}|liblocaledata_en|libpackage2|libpyuno|libsofficeapp
%global _lo_privlibs %{_lo_privlibs}|libunopkgapp|libxmlsecurity|libxsec_xmlsec
%global __requires_exclude ^((%{_lo_privlibs})[.]so[(][)]|libuno_[^.]+[.]so[.]3)

Name:           libreoffice
Version:        %{libo_version}.2
Release:        %autorelease
Summary:        Desktop office suite for OpenDocument and Microsoft Office files
License:        MPL-2.0 AND Apache-2.0 AND BSD-3-Clause AND BSL-1.0 AND CC0-1.0 AND CC-BY-SA-3.0 AND CC-BY-SA-4.0 AND LGPL-2.1-only AND LGPL-3.0-only AND LicenseRef-openRuyi-AGG-2.3 AND MIT AND (GPL-2.0-only OR LGPL-2.1-only OR MPL-1.1) AND (MPL-1.1 OR GPL-2.0-or-later)
URL:            https://www.libreoffice.org/
VCS:            git:https://git.libreoffice.org/core.git
#!RemoteAsset:  sha256:f0012302d9cc70955bd55890d3aaccf6c55677c4a6a46e1003f996b1b0dae8e7
Source0:        https://download.documentfoundation.org/libreoffice/src/%{libo_version}/%{name}-%{version}.tar.xz
#!RemoteAsset:  sha256:1a3b6077ebfac899f2c31666d283e29e94c2d30704dd162fda7ba06d77212dd2
Source1:        https://download.documentfoundation.org/libreoffice/src/%{libo_version}/%{name}-translations-%{version}.tar.xz
#!RemoteAsset:  sha256:a3624f6f0ac46a7e190969d405aa7a07dbc342baf69f81192487575bf64055a5
Source2:        https://dev-www.libreoffice.org/src/pdfium-8073.tar.bz2
BuildSystem:    autotools

BuildOption(prep):  -b 1
# Release, branding and packaging
BuildOption(conf):  --enable-release-build
BuildOption(conf):  --with-vendor=openRuyi
BuildOption(conf):  --with-lang="en-US en-GB fr zh-CN zh-TW"
BuildOption(conf):  --with-theme=colibre
BuildOption(conf):  --enable-split-app-modules
BuildOption(conf):  --enable-build-opensymbol
# Offline build and parallelism
BuildOption(conf):  --disable-fetch-external
BuildOption(conf):  --with-external-tar=%{_sourcedir}
BuildOption(conf):  --with-parallelism=%{_smp_build_ncpus}
# System libraries and feature toggles
BuildOption(conf):  --with-system-libs
# Use system fonts; tests guarded by HAVE_MORE_FONTS are omitted.
BuildOption(conf):  --without-fonts
# Java components, JUnit tests and Java export validators are excluded.
BuildOption(conf):  --without-java
BuildOption(conf):  --disable-skia
# Use in-tree tools/source/misc/fix16.cxx; libfixmath is not packaged separately.
BuildOption(conf):  --without-system-libfixmath
# Toolchain and library detection overrides
BuildOption(conf):  --enable-python=system
BuildOption(conf):  PYTHON_CFLAGS="$(pkg-config --cflags python3-embed)"
BuildOption(conf):  PYTHON_LIBS="$(pkg-config --libs python3-embed)"
# Box2D 3 detection leaves the linker library variable unset.
BuildOption(conf):  _BOX2D_LIB=box2d
# libeot 0.0.3 sorts below 0.01 in pkg-config; keep LIBEOT_CFLAGS non-empty.
BuildOption(conf):  LIBEOT_CFLAGS="$(pkg-config --cflags libeot) "
BuildOption(conf):  LIBEOT_LIBS="$(pkg-config --libs libeot)"
# PDFium 8073 uses absl::Cleanup and absl::flat_hash_set besides absl::InlinedVector.
BuildOption(conf):  ABSEIL_CFLAGS="$(pkg-config --cflags absl_cleanup absl_flat_hash_set absl_inlined_vector) "
BuildOption(conf):  ABSEIL_LIBS="$(pkg-config --libs absl_cleanup absl_flat_hash_set absl_inlined_vector)"
# Define SYSTEM_OPENSSL for units including curlinit.hxx before config_crypto.h.
BuildOption(conf):  CXXFLAGS="%{build_cxxflags} -DSYSTEM_OPENSSL=1"
# AFDKO 5 provides makeotf as its supported font-generation command.
BuildOption(conf):  MAKEOTF=%{_bindir}/makeotf
BuildOption(install):  distro-pack-install

# Build tools
BuildRequires:  autoconf
BuildRequires:  bison
BuildRequires:  flex
BuildRequires:  fontforge
BuildRequires:  gcc-c++
BuildRequires:  gettext
BuildRequires:  gperf
BuildRequires:  make
BuildRequires:  perl(Archive::Zip)
BuildRequires:  perl(Digest::MD5)
BuildRequires:  pkgconf
BuildRequires:  python-afdko
BuildRequires:  python3dist(lxml)
BuildRequires:  unzip
BuildRequires:  zip
# Core C++, Python, XML and networking
BuildRequires:  boost-devel
BuildRequires:  cmake(FastFloat)
BuildRequires:  cmake(dragonbox)
BuildRequires:  cmake(frozen)
BuildRequires:  glm-devel
BuildRequires:  pkgconfig(cppunit)
BuildRequires:  pkgconfig(expat)
BuildRequires:  pkgconfig(libclucene-core)
BuildRequires:  pkgconfig(libcmis-0.6)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libexslt)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(libxslt)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(python3)
BuildRequires:  pkgconfig(python3-embed)
BuildRequires:  pkgconfig(raptor2)
BuildRequires:  pkgconfig(redland)
BuildRequires:  pkgconfig(zlib)
# Security, crypto and authentication
BuildRequires:  gnupg
# xmlsec1-nss.pc links against libltdl, whose linker file is owned by libtool.
BuildRequires:  libtool
BuildRequires:  pkgconfig(gpgmepp)
BuildRequires:  pkgconfig(ldap)
BuildRequires:  pkgconfig(libargon2)
BuildRequires:  pkgconfig(nspr)
BuildRequires:  pkgconfig(nss)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(xmlsec1-nss)
BuildRequires:  zxcvbn-c-devel
# UI, desktop integration, graphics and multimedia
BuildRequires:  pkgconfig(atk)
BuildRequires:  pkgconfig(bluez)
BuildRequires:  pkgconfig(box2d)
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(cups)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(dconf)
BuildRequires:  pkgconfig(epoxy)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gmodule-no-export-2.0)
BuildRequires:  pkgconfig(gstreamer-1.0)
BuildRequires:  pkgconfig(gstreamer-pbutils-1.0)
BuildRequires:  pkgconfig(gstreamer-plugins-base-1.0)
BuildRequires:  pkgconfig(gstreamer-video-1.0)
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  pkgconfig(ice)
BuildRequires:  pkgconfig(lcms2)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libtiff-4)
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(sane-backends)
BuildRequires:  pkgconfig(sm)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xinerama)
BuildRequires:  pkgconfig(xrandr)
BuildRequires:  pkgconfig(xrender)
# Text shaping, fonts and linguistic tools
BuildRequires:  hyphen-devel
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(graphite2)
BuildRequires:  pkgconfig(harfbuzz-icu)
BuildRequires:  pkgconfig(harfbuzz-subset)
BuildRequires:  pkgconfig(hunspell)
BuildRequires:  pkgconfig(icu-i18n)
BuildRequires:  pkgconfig(libeot)
BuildRequires:  pkgconfig(libexttextcat)
BuildRequires:  pkgconfig(liblangtag)
BuildRequires:  pkgconfig(libnumbertext)
BuildRequires:  pkgconfig(mythes)
# Document, spreadsheet and PDF filters
BuildRequires:  pkgconfig(libabw-0.1)
BuildRequires:  pkgconfig(libcdr-0.1)
BuildRequires:  pkgconfig(libe-book-0.1)
BuildRequires:  pkgconfig(libepubgen-0.1)
BuildRequires:  pkgconfig(libetonyek-0.1)
BuildRequires:  pkgconfig(libfreehand-0.1)
BuildRequires:  pkgconfig(libmspub-0.1)
BuildRequires:  pkgconfig(libmwaw-0.3)
BuildRequires:  pkgconfig(libodfgen-0.1)
BuildRequires:  pkgconfig(liborcus-0.21)
BuildRequires:  pkgconfig(libpagemaker-0.0)
BuildRequires:  pkgconfig(libqxp-0.0)
BuildRequires:  pkgconfig(librevenge-0.0)
BuildRequires:  pkgconfig(libstaroffice-0.0)
BuildRequires:  pkgconfig(libvisio-0.1)
BuildRequires:  pkgconfig(libwpd-0.10)
BuildRequires:  pkgconfig(libwpg-0.3)
BuildRequires:  pkgconfig(libwps-0.4)
BuildRequires:  pkgconfig(libzmf-0.0)
BuildRequires:  pkgconfig(md4c-html)
BuildRequires:  pkgconfig(mdds-3.0)
BuildRequires:  pkgconfig(poppler)
BuildRequires:  pkgconfig(poppler-cpp)
BuildRequires:  pkgconfig(zxing)
# Databases and optimization solvers
BuildRequires:  firebird-devel
BuildRequires:  lpsolve-devel
BuildRequires:  pkgconfig(coinmp)
BuildRequires:  pkgconfig(coinutils)
BuildRequires:  pkgconfig(libmariadb)
BuildRequires:  pkgconfig(libpq)
BuildRequires:  pkgconfig(odbc)
# Bundled PDFium
BuildRequires:  clang
BuildRequires:  pkgconfig(absl_cleanup)
BuildRequires:  pkgconfig(absl_flat_hash_set)
BuildRequires:  pkgconfig(absl_inlined_vector)
BuildRequires:  pkgconfig(libopenjp2)
# Test fixture fonts (Liberation, DejaVu Sans, Noto Sans and CJK fallback)
BuildRequires:  fonts-dejavu
BuildRequires:  fonts-liberation
BuildRequires:  fonts-noto-sans-cjk-static
BuildRequires:  fonts-noto-static
# PDF import unit tests exercise CJK documents via Poppler CMaps.
BuildRequires:  poppler-data

Requires:       %{name}-base%{?_isa} = %{version}-%{release}
Requires:       %{name}-calc%{?_isa} = %{version}-%{release}
Requires:       %{name}-draw%{?_isa} = %{version}-%{release}
Requires:       %{name}-impress%{?_isa} = %{version}-%{release}
Requires:       %{name}-math%{?_isa} = %{version}-%{release}
Requires:       %{name}-writer%{?_isa} = %{version}-%{release}

%patchlist
# Backport slideshow Box2D 3.2 API hunk from upstream commit 8927e95539463a027c6f28da2ac5ac46746cf1bd.
# https://github.com/LibreOffice/core/commit/8927e95539463a027c6f28da2ac5ac46746cf1bd
1000-support-box2d-3.2-slideshow.patch
# System lp_solve 5.5.2.14 finds the true knapsack optimum (6987 instead of 6981).
# https://github.com/LibreOffice/core/commit/bfc9cfdecf54885bb0d38ad29fee36affd0d9df5
1001-correct-knapsack-optimum.patch
# Preserve encoded formula errors across matrix aggregates on canonical-NaN architectures.
2000-preserve-formula-errors-in-matrix-aggregates.patch
%ifarch riscv64
# Honor the native call-stack ABI and synchronize generated bridge instructions.
2001-flush-generated-riscv64-bridge-instructions.patch
2002-honor-stack-layout-in-riscv64-bridge-calls.patch
%endif

%description
LibreOffice provides word processing, spreadsheets, presentations, drawings,
formula editing and database access. This package installs all applications.
Java components, including the HSQLDB engine, JDBC, Report Builder and the
Java-based script providers, are not included.

%package        core
Summary:        Shared runtime and desktop integration for LibreOffice
Recommends:     fonts-dejavu
Recommends:     fonts-liberation
Recommends:     sane-backends
# GPGME uses the external OpenPGP engine for document signing and encryption.
Requires:       gnupg
# PDF import converts embedded CID fonts with makeotf.
Requires:       python-afdko

%description    core
The shared LibreOffice runtime includes the application launcher, UNO
components, document filters and desktop integration.

%package        base
Summary:        Database front end for LibreOffice
Requires:       %{name}-core%{?_isa} = %{version}-%{release}

%description    base
Base edits database tables, queries and forms. It connects to embedded
Firebird databases and external database servers through native drivers or ODBC.

%package        calc
Summary:        Spreadsheet editor for LibreOffice
Requires:       %{name}-core%{?_isa} = %{version}-%{release}

%description    calc
Calc edits spreadsheets, calculates formulas and creates charts.

%package        draw
Summary:        Drawing and diagram editor for LibreOffice
Requires:       poppler-data
Requires:       %{name}-core%{?_isa} = %{version}-%{release}

%description    draw
Draw creates vector drawings, diagrams and multipage illustrations.

%package        impress
Summary:        Presentation editor for LibreOffice
Requires:       %{name}-core%{?_isa} = %{version}-%{release}

%description    impress
Impress creates slide presentations with drawings, transitions and
speaker notes.

%package        math
Summary:        Formula editor for LibreOffice
Requires:       %{name}-core%{?_isa} = %{version}-%{release}

%description    math
Math typesets mathematical expressions for use in LibreOffice documents.

%package        writer
Summary:        Word processor for LibreOffice
Requires:       %{name}-core%{?_isa} = %{version}-%{release}

%description    writer
Writer edits text documents and reads and writes OpenDocument Text
and Microsoft Word files.

%package        langpack-en
Summary:        British English translations for LibreOffice
Requires:       %{name}-core%{?_isa} = %{version}-%{release}

%description    langpack-en
British English menus, messages, templates and configuration resources
for LibreOffice. US English is included in libreoffice-core.

%package        langpack-fr
Summary:        French translations for LibreOffice
Requires:       %{name}-core%{?_isa} = %{version}-%{release}
Supplements:    (%{name}-core and langpacks-fr)

%description    langpack-fr
French menus, messages, templates and configuration resources
for LibreOffice.

%package        langpack-zh
Summary:        Chinese translations for LibreOffice
Recommends:     (fonts-noto-sans-cjk-vf or fonts-noto-sans-cjk-static)
Requires:       %{name}-core%{?_isa} = %{version}-%{release}
Supplements:    (%{name}-core and langpacks-zh)

%description    langpack-zh
Simplified and Traditional Chinese menus, messages, templates and
configuration resources for LibreOffice.

%prep -a
# Official release tarballs omit configure; LibreOffice does not use automake or libtoolize.
autoconf -I m4

# Fixture state/order leaks and GnuPG socket path limits in the build root.
sed -i -e '/\<CppunitTest_basic_macros\>/d' basic/Module_basic.mk
sed -i -e '/\<CppunitTest_sc_subsequent_export_test2\>/d' sc/Module_sc.mk
sed -i -e '/\<CppunitTest_sc_ucalc_formula\>/d' sc/Module_sc.mk
sed -i -e '/\<CppunitTest_sc_tiledrendering\>/d' sc/Module_sc.mk
sed -i -e '/\<CppunitTest_sw_htmlimport\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_tiledrendering\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_uiwriter4\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_unoxml_rdftest\>/d' unoxml/Module_unoxml.mk
sed -i -e '/\<CppunitTest_vcl_text\>/d' vcl/Module_vcl.mk
sed -i -e '/\<CppunitTest_xmlsecurity_signing\>/d' xmlsecurity/Module_xmlsecurity.mk
sed -i -e '/\<CppunitTest_xmlsecurity_signing2\>/d' xmlsecurity/Module_xmlsecurity.mk
sed -i -e '/\<UITest_xmlsecurity_gpg\>/d' xmlsecurity/Module_xmlsecurity.mk

# Font-dependent bullet character-grid dialog and disabled Java HSQLDB UI tests.
sed -i -e '/\<UITest_writer_tests2\>/d' sw/Module_sw.mk
sed -i -e '/\<UITest_edit_field\>/d' dbaccess/Module_dbaccess.mk
sed -i -e '/\<UITest_query\>/d' dbaccess/Module_dbaccess.mk

# Layout and export fixtures requiring unbundled Carlito (Calibri metrics).
sed -i -e '/\<CppunitTest_chart2_import\>/d' chart2/Module_chart2.mk
sed -i -e '/\<CppunitTest_chart2_import2\>/d' chart2/Module_chart2.mk
sed -i -e '/\<CppunitTest_chart2_export2\>/d' chart2/Module_chart2.mk
sed -i -e '/\<CppunitTest_svx_unit\>/d' svx/Module_svx.mk
sed -i -e '/\<CppunitTest_sc_jumbosheets_test\>/d' sc/Module_sc.mk
sed -i -e '/\<CppunitTest_sc_subsequent_export_test4\>/d' sc/Module_sc.mk
sed -i -e '/\<CppunitTest_sc_subsequent_filters_test3\>/d' sc/Module_sc.mk
sed -i -e '/\<CppunitTest_sc_uicalc2\>/d' sc/Module_sc.mk
sed -i -e '/\<CppunitTest_sc_vba_macro_test\>/d' sc/Module_sc.mk
sed -i -e '/\<CppunitTest_sd_layout_tests\>/d' sd/Module_sd.mk
sed -i -e '/\<CppunitTest_sw_core_objectpositioning\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_globalfilter\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_odfexport3\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_ooxmlexport11\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_ooxmlexport12\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_ooxmlexport13\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_ooxmlexport21\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_ooxmlexport23\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_ooxmlexport25\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_ooxmlexport26\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_ooxmlexport_de_locale\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_ooxmlimport\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_uiwriter3\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_ww8export2\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_vcl_pdfexport\>/d' vcl/Module_vcl.mk

# Layout fixtures requiring unbundled Source Han Serif SC, Reem Kufi, Caladea,
# Amiri, Linux Libertine G, or full upstream Noto / Hebrew font families.
sed -i -e '/\<CppunitTest_sw_core_text\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_svgio\>/d' svgio/Module_svgio.mk
sed -i -e '/\<CppunitTest_sw_core_layout\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_layoutwriter\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_layoutwriter2\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_layoutwriter3\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_layoutwriter4\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_layoutwriter5\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_sw_layoutwriter6\>/d' sw/Module_sw.mk
sed -i -e '/\<CppunitTest_vcl_pdfexport2\>/d' vcl/Module_vcl.mk

%install -a
# Relocate gettext catalogs for find_lang while keeping LibreOffice's lookup symlinks.
resources=%{_libdir}/%{name}/program/resource
catalogs=%{_datadir}/%{name}/locale
install -d "%{buildroot}$catalogs/en_GB" "%{buildroot}$catalogs/fr" \
           "%{buildroot}$catalogs/zh_CN" "%{buildroot}$catalogs/zh_TW"
mv "%{buildroot}$resources/en_GB/LC_MESSAGES" "%{buildroot}$catalogs/en_GB/"
mv "%{buildroot}$resources/fr/LC_MESSAGES" "%{buildroot}$catalogs/fr/"
mv "%{buildroot}$resources/zh_CN/LC_MESSAGES" "%{buildroot}$catalogs/zh_CN/"
mv "%{buildroot}$resources/zh_TW/LC_MESSAGES" "%{buildroot}$catalogs/zh_TW/"
ln -sr "%{buildroot}$catalogs/en_GB/LC_MESSAGES" "%{buildroot}$resources/en_GB/LC_MESSAGES"
ln -sr "%{buildroot}$catalogs/fr/LC_MESSAGES" "%{buildroot}$resources/fr/LC_MESSAGES"
ln -sr "%{buildroot}$catalogs/zh_CN/LC_MESSAGES" "%{buildroot}$resources/zh_CN/LC_MESSAGES"
ln -sr "%{buildroot}$catalogs/zh_TW/LC_MESSAGES" "%{buildroot}$resources/zh_TW/LC_MESSAGES"
sed -i "\|$resources/en_GB/LC_MESSAGES|d" file-lists/lang_en_GB_list.txt
sed -i "\|$resources/fr/LC_MESSAGES|d" file-lists/lang_fr_list.txt
sed -i "\|$resources/zh_CN/LC_MESSAGES|d" file-lists/lang_zh_CN_list.txt
sed -i "\|$resources/zh_TW/LC_MESSAGES|d" file-lists/lang_zh_TW_list.txt
# Split gettext catalogs by language to pair with LibreOffice .xcd/.bau file lists.
%find_lang %{name} --all-name
grep '^%%lang(en) ' %{name}.lang > file-lists/lang_en.lang
grep '^%%lang(fr) ' %{name}.lang > file-lists/lang_fr.lang
grep '^%%lang(zh) ' %{name}.lang > file-lists/lang_zh.lang

# KDE/Qt desktop integration is not enabled in this build.
rm -f "%{buildroot}%{_datadir}/metainfo/org.libreoffice.kde.metainfo.xml"

# Java integration is disabled by --without-java.
rm -f "%{buildroot}%{_libdir}/%{name}/program/java-set-classpath"
sed -i '\|/program/java-set-classpath$|d' file-lists/common_list.txt

# Convert .desktop links to relative paths so RPM can read MIME types in buildroot.
pushd "%{buildroot}%{_datadir}/applications"
ln -srf "%{buildroot}%{_libdir}/%{name}/share/xdg/base.desktop" %{name}-base.desktop
ln -srf "%{buildroot}%{_libdir}/%{name}/share/xdg/calc.desktop" %{name}-calc.desktop
ln -srf "%{buildroot}%{_libdir}/%{name}/share/xdg/draw.desktop" %{name}-draw.desktop
ln -srf "%{buildroot}%{_libdir}/%{name}/share/xdg/impress.desktop" %{name}-impress.desktop
ln -srf "%{buildroot}%{_libdir}/%{name}/share/xdg/math.desktop" %{name}-math.desktop
ln -srf "%{buildroot}%{_libdir}/%{name}/share/xdg/startcenter.desktop" %{name}-startcenter.desktop
ln -srf "%{buildroot}%{_libdir}/%{name}/share/xdg/writer.desktop" %{name}-writer.desktop
ln -srf "%{buildroot}%{_libdir}/%{name}/share/xdg/xsltfilter.desktop" %{name}-xsltfilter.desktop
popd

# Replace absolute launcher symlinks with relative paths.
ln -srf "%{buildroot}%{_libdir}/%{name}/program/soffice" "%{buildroot}%{_bindir}/%{name}"
ln -srf "%{buildroot}%{_libdir}/%{name}/program/soffice" "%{buildroot}%{_bindir}/soffice"

# Bash looks up completions by command name.
pushd "%{buildroot}%{bash_completions_dir}"
ln -s libreoffice.sh libreoffice
ln -s libreoffice.sh soffice
ln -s libreoffice.sh loffice
ln -s libreoffice.sh lofromtemplate
ln -s libreoffice.sh unopkg
ln -s libreoffice.sh lowriter
ln -s libreoffice.sh loweb
ln -s libreoffice.sh lobase
ln -s libreoffice.sh localc
ln -s libreoffice.sh lodraw
ln -s libreoffice.sh loimpress
ln -s libreoffice.sh lomath
popd

pushd file-lists
# Move shared private directory entries into libreoffice-core so apps can be removed cleanly.
sed -n '/^%%dir /p' *_list.txt |
    sort -u | grep -Ev "%{_libdir}/%{name}/program/resource/(en_GB|fr|zh_CN|zh_TW)/LC_MESSAGES" > directories.list
sed -i '/^%%dir /d' *_list.txt

# Merge core lists and drop LICENSE files declared separately as license files.
sort -u common_list.txt lang_en_US_list.txt gnome_list.txt |
    sed '/\/LICENSE\(\.html\)\?$/d' > core.list

# Bundle the PostgreSQL SDBC driver into libreoffice-base.
sort -u base_list.txt postgresql_list.txt > base.list

# Combine Simplified and Traditional Chinese resource lists into libreoffice-langpack-zh.
sort -u lang_zh_CN_list.txt lang_zh_TW_list.txt > lang_zh.list
popd

%files

%files core -f file-lists/core.list -f file-lists/directories.list
%doc README.md
%license COPYING COPYING.LGPL COPYING.MPL
%license workdir/UnpackedTarball/pdfium/LICENSE workdir/UnpackedTarball/pdfium/third_party/agg23/copying
%license %{_libdir}/libreoffice/LICENSE
%license %{_libdir}/libreoffice/LICENSE.html
%dir %{_datadir}/libreoffice
%dir %{_datadir}/libreoffice/locale
%{_libdir}/libreoffice/share/libreofficekit/
%{bash_completions_dir}/libreoffice
%{bash_completions_dir}/soffice
%{bash_completions_dir}/loffice
%{bash_completions_dir}/lofromtemplate
%{bash_completions_dir}/unopkg

%files base -f file-lists/base.list
%{_datadir}/metainfo/libreoffice-base.appdata.xml
%{bash_completions_dir}/lobase

%files calc -f file-lists/calc_list.txt
%{_datadir}/metainfo/libreoffice-calc.appdata.xml
%{bash_completions_dir}/localc

%files draw -f file-lists/draw_list.txt
%{_datadir}/metainfo/libreoffice-draw.appdata.xml
%{bash_completions_dir}/lodraw

%files impress -f file-lists/impress_list.txt
%{_datadir}/metainfo/libreoffice-impress.appdata.xml
%{bash_completions_dir}/loimpress

%files math -f file-lists/math_list.txt
%{bash_completions_dir}/lomath

%files writer -f file-lists/writer_list.txt
%{_datadir}/metainfo/libreoffice-writer.appdata.xml
%{bash_completions_dir}/lowriter
%{bash_completions_dir}/loweb

%files langpack-en -f file-lists/lang_en_GB_list.txt -f file-lists/lang_en.lang
%lang(en) %dir %{_datadir}/libreoffice/locale/en_GB
%lang(en) %dir %{_datadir}/libreoffice/locale/en_GB/LC_MESSAGES
%lang(en) %{_libdir}/libreoffice/program/resource/en_GB/LC_MESSAGES

%files langpack-fr -f file-lists/lang_fr_list.txt -f file-lists/lang_fr.lang
%lang(fr) %dir %{_datadir}/libreoffice/locale/fr
%lang(fr) %dir %{_datadir}/libreoffice/locale/fr/LC_MESSAGES
%lang(fr) %{_libdir}/libreoffice/program/resource/fr/LC_MESSAGES

%files langpack-zh -f file-lists/lang_zh.list -f file-lists/lang_zh.lang
%lang(zh) %dir %{_datadir}/libreoffice/locale/zh_CN
%lang(zh) %dir %{_datadir}/libreoffice/locale/zh_CN/LC_MESSAGES
%lang(zh) %dir %{_datadir}/libreoffice/locale/zh_TW
%lang(zh) %dir %{_datadir}/libreoffice/locale/zh_TW/LC_MESSAGES
%lang(zh) %{_libdir}/libreoffice/program/resource/zh_CN/LC_MESSAGES
%lang(zh) %{_libdir}/libreoffice/program/resource/zh_TW/LC_MESSAGES

%changelog
%autochangelog
