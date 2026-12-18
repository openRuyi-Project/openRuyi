# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global psl_dir %{_datadir}/publicsuffix
%global psl_file %{psl_dir}/public_suffix_list.dat

Name:           libpsl
Version:        0.23.3
Release:        %autorelease
Summary:        C library for the Public Suffix List
License:        MIT AND BSD-3-Clause AND MPL-2.0
URL:            https://rockdaboot.github.io/libpsl
VCS:            git:https://github.com/rockdaboot/libpsl
#!RemoteAsset:  sha256:6ae8b6bd4d8632ca0808f496d490f92adf27fee1b4747505ee1a1f2d42a278b9
Source:         https://github.com/rockdaboot/libpsl/archive/refs/tags/%{version}.tar.gz
BuildSystem:    meson

# Ignore relative built-in PSL paths; https://github.com/rockdaboot/libpsl/pull/320
Patch2000:      2000-ignore-relative-builtin-psl-paths.patch
# Preserve an explicitly configured PSL path; https://github.com/rockdaboot/libpsl/pull/320
Patch2001:      2001-keep-explicit-psl-file-path.patch

BuildOption(conf):  -Ddocs=false
BuildOption(conf):  -Druntime=libidn2
BuildOption(conf):  -Dbuiltin=true
BuildOption(conf):  -Dpsl_distfile=%{psl_file}
BuildOption(conf):  -Dpsl_file=%{psl_file}
BuildOption(conf):  -Dpsl_testfile=%{psl_dir}/test_psl.txt

BuildRequires:  meson
BuildRequires:  gcc
BuildRequires:  pkgconfig(libidn2)
BuildRequires:  libunistring-devel
BuildRequires:  publicsuffix-list
BuildRequires:  pkgconfig(python3)

Requires:       publicsuffix-list

%description
libpsl is a C library to handle the Public Suffix List, used by web clients to
manage cookies, certificates, and domain highlighting.

%package        devel
Summary:        Development files for %{name}
License:        MIT
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains libraries and header files for
developing applications that use %{name}.

%package     -n psl
Summary:        Command-line utility to explore the Public Suffix List
License:        MIT

%description -n psl
This package contains a command-line utility to explore the Public Suffix List.

%package     -n psl-make-dafsa
Summary:        Compiles the Public Suffix List into DAFSA form
License:        BSD-3-Clause
BuildArch:      noarch

%description -n psl-make-dafsa
This script compiles a plain text Public Suffix List into a
Deterministic Acyclic Finite State Automaton (DAFSA).

%prep -a
cp -p %{psl_dir}/index.txt MPL-2.0.txt
%py3_shebang_fix src/psl-make-dafsa

%check -a
# Verify the staged library rather than the build host's copy.
list=%{_datadir}/publicsuffix/public_suffix_list.dat
LC_ALL=C LD_LIBRARY_PATH=%{buildroot}%{_libdir} %{buildroot}%{_bindir}/psl --print-info > psl-info
grep -Fx "dist filename: $list" psl-info
grep -Fx "builtin filename: $list" psl-info
grep -Fx "builtin SHA1 file hash: $(sha1sum "$list" | cut -d' ' -f1)" psl-info

%files
%license LICENSE src/LICENSE.chromium MPL-2.0.txt
%{_libdir}/libpsl.so.5
%{_libdir}/libpsl.so.5.*

%files devel
%doc AUTHORS NEWS
%{_includedir}/libpsl.h
%{_libdir}/libpsl.so
%{_libdir}/pkgconfig/libpsl.pc

%files -n psl
%doc AUTHORS NEWS
%license LICENSE
%{_bindir}/psl
%{_mandir}/man1/psl.1*

%files -n psl-make-dafsa
%license src/LICENSE.chromium
%{_bindir}/psl-make-dafsa
%{_mandir}/man1/psl-make-dafsa.1*

%changelog
%autochangelog
