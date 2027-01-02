# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond doc 0
%bcond tests 0
%global mutest_commit f0dcb2a48a4a8ef3dc1f7327bb0d4056a798c1a7

Name:           graphene
Version:        1.10.8
Release:        %autorelease
Summary:        Thin layer of types for graphic libraries
License:        MIT
URL:            https://github.com/ebassi/graphene
#!RemoteAsset:  sha256:922dc109d2dc5dc56617a29bd716c79dd84db31721a8493a13a5f79109a4a4ed
Source0:        https://github.com/ebassi/graphene/archive/refs/tags/%{version}.tar.gz
# Graphene 1.10.8's upstream submodule revision, used as an offline fallback.
#!RemoteAsset:  sha256:8e5728113f7247bd6f6655dae94642f646c03b747f44724a6dc2e5f95a627d99
Source1:        https://github.com/ebassi/mutest/archive/%{mutest_commit}/mutest-%{mutest_commit}.tar.gz
BuildSystem:    meson

%if %{with doc}
BuildOption(conf):  -Dgtk_doc=true
%else
BuildOption(conf):  -Dgtk_doc=false
%endif
%if %{with tests}
BuildOption(conf):  --wrap-mode=nodownload
BuildOption(conf):  --force-fallback-for=mutest-1
BuildOption(conf):  -Dinstalled_tests=true
%else
BuildOption(conf):  -Dinstalled_tests=false
%endif

BuildRequires:  meson
BuildRequires:  gcc
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(gobject-introspection-1.0)
%if %{with doc}
BuildRequires:  gtk-doc
%endif
%if %{with tests}
BuildRequires:  python3dist(pygobject)
%endif

%description
Graphene provides a small set of mathematical types needed to implement graphic
libraries that deal with 2D and 3D transformations and projections.

%package        devel
Summary:        Development files for %{name}
%if %{with tests}
Provides:       bundled(mutest) = 2019.1
%endif
Requires:       %{name}%{?_isa} = %{version}-%{release}
%if %{with tests}
Requires:       python3dist(pygobject)
%endif

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%prep -a
%if %{with tests}
rmdir subprojects/mutest
tar -xf %{SOURCE1} -C subprojects
mv subprojects/mutest-%{mutest_commit} subprojects/mutest
%endif

%install -a
%if %{with tests}
test -x %{buildroot}%{_libexecdir}/installed-tests/graphene-1.0/vec2
%endif
%if %{without tests}
# Upstream installs introspection.py even when installed_tests is false.
rm -rf %{buildroot}%{_libexecdir}/installed-tests/graphene-1.0
%endif

%files
%license LICENSE.txt
%doc README.md
%{_libdir}/girepository-1.0/
%{_libdir}/libgraphene-1.0.so.0*

%files devel
%if %{with tests}
%license subprojects/mutest/LICENSE.txt
%endif
%{_includedir}/graphene-1.0/
%dir %{_libdir}/graphene-1.0
%{_libdir}/graphene-1.0/include/
%{_libdir}/libgraphene-1.0.so
%{_libdir}/pkgconfig/graphene-1.0.pc
%{_libdir}/pkgconfig/graphene-gobject-1.0.pc
%{_datadir}/gir-1.0/
%if %{with doc}
%{_datadir}/gtk-doc/
%endif
%if %{with tests}
%dir %{_libexecdir}/installed-tests
%{_libexecdir}/installed-tests/graphene-1.0/
%dir %{_datadir}/installed-tests
%{_datadir}/installed-tests/graphene-1.0/
%endif

%changelog
%autochangelog
