# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Pagerd <zhuxuchang@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond check 1

# OCaml's bytecode custom runtime generates camlprim.c with generic C primitive
# prototypes that trigger -Wlto-type-mismatch against LTO-enabled libcamlrun.a
# and fail the upstream testsuite.
%global _lto_cflags %{nil}

Name:           ocaml
Version:        5.2.1
Release:        %autorelease
Summary:        OCaml compiler and programming environment
License:        LGPL-2.1-only WITH OCaml-LGPL-linking-exception
URL:            https://ocaml.org
VCS:            git:https://github.com/ocaml/ocaml.git
#!RemoteAsset:  sha256:2d0f8090951a97a2c0e5b8a11e90096c0e1791d2e471e4a67f87e3b974044cd0
Source0:        https://github.com/ocaml/ocaml/releases/download/%{version}/ocaml-%{version}.tar.gz
BuildSystem:    autotools

# RPM configure passes --host and --libdir=/usr/lib64; OCaml's configure expects
# an unprefixed assembler and an ocaml/ subdirectory for its standard library.
BuildOption(conf):  AS=as
BuildOption(conf):  --libdir=%{_libdir}/ocaml
BuildOption(conf):  --disable-naked-pointers-checker
%if %{with check}
BuildOption(conf):  --enable-ocamltest
%endif

BuildRequires:  binutils
BuildRequires:  gawk
BuildRequires:  make
BuildRequires:  ocaml-srpm-macros
%if %{with check}
BuildRequires:  parallel
%endif

Requires:       %{name}-runtime = %{version}-%{release}
Requires:       binutils
Requires:       gcc

%description
OCaml is a general-purpose, industrial-strength programming language with an
emphasis on expressiveness and safety. This package provides the OCaml
bytecode and native-code compilers, standard library, and development tools.

%package        runtime
Summary:        OCaml runtime environment

%description    runtime
This package contains the runtime environment required to execute OCaml
bytecode programs and dynamically loaded C stub libraries.

%build
# Build ocamlc.opt before full parallel world.opt to avoid an upstream
# Makefile race where otherlibs/dynlink invokes ocamlc.opt while it is linked.
%make_build world
%make_build opt
%make_build ocamlc.opt
%make_build world.opt

%install -a
# Ensure stublibs directory exists
mkdir -p %{buildroot}%{_libdir}/ocaml/stublibs

# Remove duplicate license and Windows-only doc installed by upstream Makefile
rm -f %{buildroot}%{_docdir}/%{name}/LICENSE \
      %{buildroot}%{_docdir}/%{name}/README.win32.adoc

%check
%{buildroot}%{_bindir}/ocamlc -version
%ifarch %{ocaml_native_compiler}
%{buildroot}%{_bindir}/ocamlopt -version
%endif
%if %{with check}
%make_build ocamltest
make -C testsuite -j%{?_smp_build_ncpus} parallel
%endif

%files
%license LICENSE
%doc README.adoc Changes
%{_bindir}/ocaml
%{_bindir}/ocamlc
%{_bindir}/ocamlc.byte
%{_bindir}/ocamlc.opt
%{_bindir}/ocamlcmt
%{_bindir}/ocamlcp
%{_bindir}/ocamldebug
%{_bindir}/ocamldep
%{_bindir}/ocamldep.byte
%{_bindir}/ocamldep.opt
%{_bindir}/ocamldoc
%{_bindir}/ocamldoc.opt
%{_bindir}/ocamllex
%{_bindir}/ocamllex.byte
%{_bindir}/ocamllex.opt
%{_bindir}/ocamlmklib
%{_bindir}/ocamlmktop
%{_bindir}/ocamlobjinfo
%{_bindir}/ocamlobjinfo.byte
%{_bindir}/ocamlobjinfo.opt
%{_bindir}/ocamlopt
%{_bindir}/ocamlopt.byte
%{_bindir}/ocamlopt.opt
%{_bindir}/ocamloptp
%{_bindir}/ocamlprof
%{_bindir}/ocamlyacc
%{_libdir}/ocaml/
%exclude %{_libdir}/ocaml/ld.conf
%exclude %{_libdir}/ocaml/stublibs/
%{_mandir}/man1/*
%{_mandir}/man3/*

%files runtime
%license LICENSE
%{_bindir}/ocamlrun
%{_bindir}/ocamlrund
%{_bindir}/ocamlruni
%dir %{_libdir}/ocaml
%{_libdir}/ocaml/ld.conf
%{_libdir}/ocaml/stublibs/

%changelog
%autochangelog
