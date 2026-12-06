# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Sun Yuechi <sunyuechi@iscas.ac.cn>
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global version_suffix %{lua: \
  local v = rpm.expand("%{version}") \
  local _, count = v:gsub("%.", "") \
  print(count > 1 and "-stable" or "") \
}

# Avoid OOM on RISC-V builders
%define _lto_cflags %{nil}
%global _smp_build_ncpus 16

Name:           dpdk
Version:        26.11
Release:        %autorelease
Summary:        Set of libraries and drivers for fast packet processing
License:        BSD-3-Clause AND GPL-2.0-only AND LGPL-2.1-only
URL:            http://dpdk.org
VCS:            git:https://github.com/DPDK/dpdk
#!RemoteAsset:  sha256:392b7be5d830ecd6842ce12f5dbd530f8211c20efebc65e7992dfe15ee32ed33
Source:         https://fast.dpdk.org/rel/dpdk-%{version}.tar.xz
BuildSystem:    meson

%global dpdk_isa generic
%ifarch riscv64
%if "%{openruyi_riscv_arch}" == "-march=rva23u64"
%global dpdk_isa rva23u64
%endif
%endif

BuildOption(prep):  -p1 -n dpdk%{version_suffix}-%{version}
BuildOption(conf):  -Dcpu_instruction_set=%{dpdk_isa}

BuildRequires:  meson
BuildRequires:  python3dist(pyelftools)
BuildRequires:  gcc
BuildRequires:  linux-headers
BuildRequires:  libpcap-devel
BuildRequires:  zlib-devel
BuildRequires:  isa-l-devel
BuildRequires:  numactl-devel
BuildRequires:  openssl-devel
BuildRequires:  rdma-core-devel
BuildRequires:  pkgconfig(libarchive)

%patchlist
# DPDK upstream keeps this optimization disabled by default.
1004-enable-riscv-small-memcpy.patch
# https://patchwork.dpdk.org/project/dpdk/list/?series=37433
1005-riscv-zbc-crc.patch
# https://patches.dpdk.org/project/dpdk/patch/890bc1ae8c469d644e529a42924ed463bb606df4.1794162421.git.sunyuechi@iscas.ac.cn/
1006-eal-riscv-add-support-for-zawrs-extension.patch

%description
The Data Plane Development Kit is a set of libraries and drivers for
fast packet processing in the user space.

%package        devel
Summary:        Data Plane Development Kit development files
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       rdma-core-devel

%description    devel
This package contains the headers and other files needed for developing
applications with the Data Plane Development Kit.

%package        tools
Summary:        Tools for setting up Data Plane Development Kit environment
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kmod
Requires:       pciutils
Requires:       iproute2
Requires:       which
Requires:       python3dist(pyelftools)

%description    tools
%{summary}

%conf -p
# At -O3 GCC inlines the match checks in the RISC-V vector ACL loops.
export CFLAGS="%{build_cflags} -O3"
export CXXFLAGS="%{build_cxxflags} -O3"

# Skip. Require environments with hugepages, etc.
%check

%files
%{_bindir}/dpdk-testpmd
%{_bindir}/dpdk-proc-info
%{_libdir}/*.so.*
%{_libdir}/dpdk/pmds-*/*.so.*

%files devel
%{_includedir}/
%{_datadir}/%{name}
%exclude %{_datadir}/%{name}/telemetry-endpoints
%{_libdir}/*.so
%{_libdir}/dpdk/pmds-*/*.so
%exclude %{_libdir}/*.a
%{_libdir}/pkgconfig/libdpdk.pc
%{_libdir}/pkgconfig/libdpdk-libs.pc

%files tools
%{_bindir}/dpdk-dumpcap
%{_bindir}/dpdk-fips_validation
%{_bindir}/dpdk-pdump
%{_bindir}/dpdk-graph
%{_bindir}/dpdk-test
%{_bindir}/dpdk-test-*
%{_bindir}/dpdk-validate-bpf
%{_bindir}/dpdk-*.py
%dir %{_datadir}/%{name}
%{_datadir}/%{name}/telemetry-endpoints

%changelog
%autochangelog
