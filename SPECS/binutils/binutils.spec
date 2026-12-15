# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: laokz <zhangkai@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define upstream_version %{lua:print(rpm.expand("%{version}"):match("^[^+]+"))}
%global git_commit ff656a7c4936b02adc498fb0dd6568ea7130c5dc

# Do not set this in cflags to avoid test failures. Instead, use the LTO option
# provided by binutils.
%global _lto_cflags %{nil}

%bcond bootstrap 1

Name:           binutils
Version:        2.47+git20261210.ff656a7c4936
Release:        %autorelease
Summary:        GNU Binutils
License:        GFDL-1.3-only AND GPL-3.0-or-later
URL:            https://www.gnu.org/software/binutils/
VCS:            git:https://forge.sourceware.org/binutils-gdb/binutils-gdb-mirror.git
#!RemoteAsset:  sha256:6b32709373a17566280a1a39842f518812ce878e573a284c2af58075124484ad
Source0:        https://forge.sourceware.org/api/v1/repos/binutils-gdb/binutils-gdb-mirror/archive/%{git_commit}.tar.gz#/%{name}-%{version}.tar.gz
BuildSystem:    autotools

BuildOption(prep):  -n binutils-gdb-mirror
BuildOption(build):  -C build-dir

BuildRequires:  gcc-c++
BuildRequires:  bison
BuildRequires:  dejagnu
BuildRequires:  flex
BuildRequires:  gettext-tools
# for the testsuite
BuildRequires:  glibc-static
BuildRequires:  texinfo
BuildRequires:  zlib-ng-compat-static
BuildRequires:  perl(Pod::Man)
BuildRequires:  pkgconfig(libzstd)

Requires(post):   update-alternatives
Requires(preun):  update-alternatives

%patchlist
# Backport from upstream master to read compressed separate debug files in gprof.
# https://forge.sourceware.org/binutils-gdb/binutils-gdb-mirror/commit/745a043e6a52760b28d92340eeb804d455b80bc4
1000-gprof-enable-decompression-before-checking-separate-debug-files.patch
# Backports from Fedora f44 binutils-riscv-testsuite-fixes.patch:
# https://src.fedoraproject.org/rpms/binutils/blob/f44/f/binutils-riscv-testsuite-fixes.patch
# https://src.fedoraproject.org/rpms/binutils/c/f3398aab: allow data-reloc tests when text relocations are rejected
2000-ld-riscv-data-reloc-allow-textrels-in-tests.patch
# https://src.fedoraproject.org/rpms/binutils/c/a8edbcb: accept signed RISC-V relaxation immediates without full wildcarding
2001-ld-riscv-relax-tests-accept-signed-immediates.patch
# https://src.fedoraproject.org/rpms/binutils/c/f6c1766: accept layout-dependent RISC-V Zicfilp PLT offsets
2002-ld-riscv-zicfilp-accept-variable-plt-offset.patch
# https://src.fedoraproject.org/rpms/binutils/c/9e81b24: xfail RISC-V strip test where annotation symbols remain
2003-binutils-riscv-xfail-strip-annotation-symbol-tests.patch
# openRuyi: default PIE on RISC-V emits this diagnostic before the second
# undefined reference expected by upstream:
# relocation R_RISCV_CALL_PLT against `bar' which may bind externally can not be used when making a shared object; recompile with -fPIC
2004-ld-elf-dwarf3-accept-riscv-pie-output.patch
# Quote regexp metacharacters in RPM snapshot build paths.
# https://forge.sourceware.org/binutils-gdb/binutils-gdb-mirror/src/commit/ff656a7c4936b02adc498fb0dd6568ea7130c5dc/binutils/testsuite/binutils-all/addr2line.exp
2005-binutils-addr2line-quote-test-path.patch
# Keep direct and GOT references to undefined weak symbols consistent.
# https://sourceware.org/bugzilla/show_bug.cgi?id=32983
# https://sourceware.org/pipermail/binutils/2026-December/153225.html
2006-ld-fix-mixed-undefined-weak-references.patch

%description
C compiler utilities: ar, as, gprof, ld, nm, objcopy, objdump, ranlib,
size, strings, and strip. These utilities are needed whenever you want
to compile a program or kernel.

%package        devel
Summary:        GNU binutils (BFD development files)
License:        GPL-3.0-or-later
Provides:       binutils:%{_includedir}/bfd.h
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig(zlib)
Requires:       pkgconfig(libzstd)

%description    devel
This package includes header files and static libraries necessary to
build programs which use the GNU BFD library, which is part of
binutils.

%conf
# FIXME: upstream problem with C23.
%define _configure ../configure
mkdir build-dir
cd build-dir
# The top-level configure selects readline, libdecnumber, and libbacktrace
# independently of GDB and the simulator. Disable them for the Binutils build.
%configure --with-bugurl=%{_vendor_bug_url} \
      --with-separate-debug-dir=%{_prefix}/lib/debug \
      --with-pic --with-system-zlib \
      --enable-plugins \
      --enable-threads \
      --enable-compressed-debug-sections=gas \
      --enable-new-dtags \
      --enable-default-hash-style=gnu \
      --enable-deterministic-archives \
      --enable-compressed-debug-sections=all \
      --enable-shared \
      --enable-lto \
%if %{with bootstrap} && 0%{?do_profiling}
      --enable-pgo-build=lto \
%endif
      --disable-gprofng \
      --disable-gdb --disable-gdbserver --disable-sim \
      --disable-readline --disable-libdecnumber --disable-libbacktrace \
      --enable-colored-disassembly \
      --disable-werror
%undefine _configure

%install
cd build-dir
make DESTDIR=%{buildroot} install-info install
make DESTDIR=%{buildroot} install-bfd install-opcodes
if [ ! -f "%{buildroot}/%{_bindir}/ld.bfd" ]; then
  mv "%{buildroot}/%{_bindir}"/{ld,ld.bfd};
else
  rm -f "%{buildroot}/%{_bindir}/ld";
fi
mkdir -p "%{buildroot}/%{_sysconfdir}/alternatives";
# Keep older versions of brp-symlink happy
ln -s "%{_sysconfdir}/alternatives/ld" "%{buildroot}/%{_bindir}/ld";

chmod a+x %{buildroot}%{_libdir}/libbfd-*
chmod a+x %{buildroot}%{_libdir}/libopcodes-*
# No shared linking outside binutils
rm %{buildroot}%{_libdir}/lib{bfd,opcodes}.so
# Remove unwanted files to shut up rpm
rm -f %{buildroot}%{_infodir}/configure* $RPM_BUILD_ROOT%{_infodir}/standards.info*
rm -f %{buildroot}%{_mandir}/man1/dlltool.1 $RPM_BUILD_ROOT%{_mandir}/man1/windres.1 $RPM_BUILD_ROOT%{_mandir}/man1/windmc.1
cd ..

%find_lang %{name} --all-name --generate-subpackages

%check
# Using SOURCE_DATE_EPOCH breaks binutils’ assumptions about testing
unset SOURCE_DATE_EPOCH
cd build-dir

# Keep successful builds quiet, but print concise DejaGnu context on failure.
make RUNTESTFLAGS='TEST_TIMEOUT=600' check || {
  rc=$?
  dejagnu_sum_regex='^(FAIL|XPASS|ERROR|UNRESOLVED):'
  dejagnu_log_regex='^(FAIL|XPASS|ERROR|UNRESOLVED):|^expected:|^actual:|^output is|^returned with:|ld\.messages has'
  echo "===== DejaGnu unexpected results ====="
  find . -name '*.sum' -exec grep -HnE "$dejagnu_sum_regex" {} + || :
  echo "===== DejaGnu failure context ====="
  find . -name '*.log' -exec grep -HnE -C 5 "$dejagnu_log_regex" {} + || :
  exit $rc
}

%post
if [ "$1" = 1 ]; then
  update-alternatives --install %{_bindir}/ld ld %{_bindir}/ld.bfd 2
fi

%preun
if [ "$1" = 0 ]; then
  update-alternatives --remove ld %{_bindir}/ld.bfd
fi;

%files
%defattr(-,root,root)
%license COPYING3 COPYING3.LIB COPYING.LIB COPYING
%dir %{_prefix}/%{_host}
%dir %{_prefix}/%{_host}/lib
%{_prefix}/%{_host}/bin/*
%{_prefix}/%{_host}/lib/ldscripts
%{_libdir}/libsframe.so.*
%{_libdir}/libctf.so.*
%{_libdir}/libctf-nobfd.so.*
%dir %{_libdir}/bfd-plugins
%{_libdir}/bfd-plugins/libdep.so
%{_bindir}/*
%ghost %{_sysconfdir}/alternatives/ld
%doc %{_infodir}/*.gz
%{_libdir}/lib*-%{upstream_version}*.so
%doc %{_mandir}/man1/*.1.gz

%files devel
%defattr(-,root,root)
%license COPYING3 COPYING3.LIB COPYING.LIB COPYING
%{_includedir}/*.h
%{_libdir}/lib*.*a
%{_libdir}/libctf.so
%{_libdir}/libctf-nobfd.so
%{_libdir}/libsframe.so

%changelog
%autochangelog
