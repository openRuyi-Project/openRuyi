# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gvisor
%define go_import_path  gvisor.dev/gvisor
%define commit_id       a6f909f08a7250c080b5b70f3513e8b27b75f64a
%define source_commit   32d64686c13190f83cb8411a23b036e0e102d4f3

# Sentry ABI and assembly support is limited to x86 and Arm upstream.
# Retain all library source, but exclude the observed transitive dependents of
# unsupported hostarch, cpuid, hostsyscall, goid, hosttid, hostcpu and XDP code
# from the RISC-V compile check. The portable network stack remains checked.
%global go_riscv64_test_exclude %{shrink:
    gvisor.dev/gvisor/pkg/abi/gasket
    gvisor.dev/gvisor/pkg/abi/ib
    gvisor.dev/gvisor/pkg/abi/linux
    gvisor.dev/gvisor/pkg/abi/nvgpu
    gvisor.dev/gvisor/pkg/aio
    gvisor.dev/gvisor/pkg/bpf
    gvisor.dev/gvisor/pkg/control/client
    gvisor.dev/gvisor/pkg/control/server
    gvisor.dev/gvisor/pkg/coretag
    gvisor.dev/gvisor/pkg/cpuid
    gvisor.dev/gvisor/pkg/devutil
    gvisor.dev/gvisor/pkg/ebpf
    gvisor.dev/gvisor/pkg/erofs
    gvisor.dev/gvisor/pkg/eventchannel
    gvisor.dev/gvisor/pkg/eventfd
    gvisor.dev/gvisor/pkg/flipcall
    gvisor.dev/gvisor/pkg/fsutil
    gvisor.dev/gvisor/pkg/goid
    gvisor.dev/gvisor/pkg/hostarch
    gvisor.dev/gvisor/pkg/hostsyscall
    gvisor.dev/gvisor/pkg/hosttid
    gvisor.dev/gvisor/pkg/lisafs
    gvisor.dev/gvisor/pkg/marshal
    gvisor.dev/gvisor/pkg/marshal/primitive
    gvisor.dev/gvisor/pkg/metric
    gvisor.dev/gvisor/pkg/p9
    gvisor.dev/gvisor/pkg/pinring
    gvisor.dev/gvisor/pkg/rdma
    gvisor.dev/gvisor/pkg/ring0
    gvisor.dev/gvisor/pkg/ring0/pagetables
    gvisor.dev/gvisor/pkg/safecopy
    gvisor.dev/gvisor/pkg/safemem
    gvisor.dev/gvisor/pkg/seccomp
    gvisor.dev/gvisor/pkg/seccomp/precompiledseccomp
    gvisor.dev/gvisor/pkg/sentry/arch
    gvisor.dev/gvisor/pkg/sentry/control
    gvisor.dev/gvisor/pkg/sentry/devices/memdev
    gvisor.dev/gvisor/pkg/sentry/devices/nvproxy
    gvisor.dev/gvisor/pkg/sentry/devices/rdmaproxy
    gvisor.dev/gvisor/pkg/sentry/devices/rdmaproxy/cxproxy
    gvisor.dev/gvisor/pkg/sentry/devices/rdmaproxy/efaproxy
    gvisor.dev/gvisor/pkg/sentry/devices/rdmaproxy/genericproxy
    gvisor.dev/gvisor/pkg/sentry/devices/tpuproxy
    gvisor.dev/gvisor/pkg/sentry/devices/tpuproxy/accel
    gvisor.dev/gvisor/pkg/sentry/devices/tpuproxy/vfio
    gvisor.dev/gvisor/pkg/sentry/devices/ttydev
    gvisor.dev/gvisor/pkg/sentry/devices/tundev
    gvisor.dev/gvisor/pkg/sentry/fdcollector
    gvisor.dev/gvisor/pkg/sentry/fdimport
    gvisor.dev/gvisor/pkg/sentry/fsimpl/cgroup2fs
    gvisor.dev/gvisor/pkg/sentry/fsimpl/cgroupfs
    gvisor.dev/gvisor/pkg/sentry/fsimpl/dev
    gvisor.dev/gvisor/pkg/sentry/fsimpl/devpts
    gvisor.dev/gvisor/pkg/sentry/fsimpl/devtmpfs
    gvisor.dev/gvisor/pkg/sentry/fsimpl/ebpffd
    gvisor.dev/gvisor/pkg/sentry/fsimpl/erofs
    gvisor.dev/gvisor/pkg/sentry/fsimpl/eventfd
    gvisor.dev/gvisor/pkg/sentry/fsimpl/fsconfigfd
    gvisor.dev/gvisor/pkg/sentry/fsimpl/fuse
    gvisor.dev/gvisor/pkg/sentry/fsimpl/gofer
    gvisor.dev/gvisor/pkg/sentry/fsimpl/host
    gvisor.dev/gvisor/pkg/sentry/fsimpl/iouringfs
    gvisor.dev/gvisor/pkg/sentry/fsimpl/kernfs
    gvisor.dev/gvisor/pkg/sentry/fsimpl/lock
    gvisor.dev/gvisor/pkg/sentry/fsimpl/mountfd
    gvisor.dev/gvisor/pkg/sentry/fsimpl/mqfs
    gvisor.dev/gvisor/pkg/sentry/fsimpl/nsfs
    gvisor.dev/gvisor/pkg/sentry/fsimpl/overlay
    gvisor.dev/gvisor/pkg/sentry/fsimpl/pipefs
    gvisor.dev/gvisor/pkg/sentry/fsimpl/proc
    gvisor.dev/gvisor/pkg/sentry/fsimpl/signalfd
    gvisor.dev/gvisor/pkg/sentry/fsimpl/sockfs
    gvisor.dev/gvisor/pkg/sentry/fsimpl/sys
    gvisor.dev/gvisor/pkg/sentry/fsimpl/timerfd
    gvisor.dev/gvisor/pkg/sentry/fsimpl/tmpfs
    gvisor.dev/gvisor/pkg/sentry/fsimpl/user
    gvisor.dev/gvisor/pkg/sentry/fsmetric
    gvisor.dev/gvisor/pkg/sentry/fsutil
    gvisor.dev/gvisor/pkg/sentry/hostcpu
    gvisor.dev/gvisor/pkg/sentry/hostfd
    gvisor.dev/gvisor/pkg/sentry/hostmm
    gvisor.dev/gvisor/pkg/sentry/inet
    gvisor.dev/gvisor/pkg/sentry/kernel
    gvisor.dev/gvisor/pkg/sentry/kernel/auth
    gvisor.dev/gvisor/pkg/sentry/kernel/fasync
    gvisor.dev/gvisor/pkg/sentry/kernel/futex
    gvisor.dev/gvisor/pkg/sentry/kernel/ipc
    gvisor.dev/gvisor/pkg/sentry/kernel/memevent
    gvisor.dev/gvisor/pkg/sentry/kernel/mq
    gvisor.dev/gvisor/pkg/sentry/kernel/msgqueue
    gvisor.dev/gvisor/pkg/sentry/kernel/pipe
    gvisor.dev/gvisor/pkg/sentry/kernel/semaphore
    gvisor.dev/gvisor/pkg/sentry/kernel/shm
    gvisor.dev/gvisor/pkg/sentry/ktime
    gvisor.dev/gvisor/pkg/sentry/limits
    gvisor.dev/gvisor/pkg/sentry/loader
    gvisor.dev/gvisor/pkg/sentry/memmap
    gvisor.dev/gvisor/pkg/sentry/mm
    gvisor.dev/gvisor/pkg/sentry/pgalloc
    gvisor.dev/gvisor/pkg/sentry/platform
    gvisor.dev/gvisor/pkg/sentry/platform/kvm
    gvisor.dev/gvisor/pkg/sentry/platform/platforms
    gvisor.dev/gvisor/pkg/sentry/platform/ptrace
    gvisor.dev/gvisor/pkg/sentry/platform/slimvm
    gvisor.dev/gvisor/pkg/sentry/platform/systrap
    gvisor.dev/gvisor/pkg/sentry/platform/systrap/sysmsg
    gvisor.dev/gvisor/pkg/sentry/seccheck
    gvisor.dev/gvisor/pkg/sentry/seccheck/sinks/null
    gvisor.dev/gvisor/pkg/sentry/seccheck/sinks/remote
    gvisor.dev/gvisor/pkg/sentry/seccheck/sinks/remote/wire
    gvisor.dev/gvisor/pkg/sentry/socket
    gvisor.dev/gvisor/pkg/sentry/socket/control
    gvisor.dev/gvisor/pkg/sentry/socket/hostinet
    gvisor.dev/gvisor/pkg/sentry/socket/netfilter
    gvisor.dev/gvisor/pkg/sentry/socket/netlink
    gvisor.dev/gvisor/pkg/sentry/socket/netlink/netfilter
    gvisor.dev/gvisor/pkg/sentry/socket/netlink/nlmsg
    gvisor.dev/gvisor/pkg/sentry/socket/netlink/rdma
    gvisor.dev/gvisor/pkg/sentry/socket/netlink/route
    gvisor.dev/gvisor/pkg/sentry/socket/netlink/uevent
    gvisor.dev/gvisor/pkg/sentry/socket/netstack
    gvisor.dev/gvisor/pkg/sentry/socket/netstack/packetmmap
    gvisor.dev/gvisor/pkg/sentry/socket/plugin
    gvisor.dev/gvisor/pkg/sentry/socket/plugin/stack
    gvisor.dev/gvisor/pkg/sentry/socket/unix
    gvisor.dev/gvisor/pkg/sentry/socket/unix/transport
    gvisor.dev/gvisor/pkg/sentry/state
    gvisor.dev/gvisor/pkg/sentry/state/stateio
    gvisor.dev/gvisor/pkg/sentry/state/stateipc
    gvisor.dev/gvisor/pkg/sentry/strace
    gvisor.dev/gvisor/pkg/sentry/syscalls
    gvisor.dev/gvisor/pkg/sentry/syscalls/linux
    gvisor.dev/gvisor/pkg/sentry/time
    gvisor.dev/gvisor/pkg/sentry/vfs
    gvisor.dev/gvisor/pkg/sentry/vfs/memxattr
    gvisor.dev/gvisor/pkg/sentry/watchdog
    gvisor.dev/gvisor/pkg/sighandling
    gvisor.dev/gvisor/pkg/syserr
    gvisor.dev/gvisor/pkg/tcpip/link/sharedmem
    gvisor.dev/gvisor/pkg/tcpip/link/xdp
    gvisor.dev/gvisor/pkg/tcpip/nftables
    gvisor.dev/gvisor/pkg/unet
    gvisor.dev/gvisor/pkg/urpc
    gvisor.dev/gvisor/pkg/usermem
    gvisor.dev/gvisor/pkg/xdp
}

Name:           go-gvisor-gvisor
Version:        0+git20260915.a6f909f
Release:        %autorelease
Summary:        Go packages from the gVisor application kernel
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://github.com/gvisor/gvisor
#!RemoteAsset:  sha256:53862b317cbf75559b4487785ffa594f2d2d854d682e142a09ed96f2bebda9cd
Source0:        https://github.com/gvisor/gvisor/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
# The synthetic Go commit identifies this source commit in its merge message.
#!RemoteAsset:  sha256:8be278a5f1598cf11affb8c1a9e6979cb0f65b2c7779620c0b84d6d693870a68
Source1:        https://github.com/gvisor/gvisor/archive/%{source_commit}.tar.gz#/gvisor-vdso-%{source_commit}.tar.gz
# Portable libc/kernel headers only; compilation uses the distribution Clang.
#!RemoteAsset:  sha256:ebe6eb7006f6bbb72e54bd25d0675f2794084909d63a95aa315f2dcf2af5fd99
Source2:        https://github.com/ziglang/zig/archive/refs/tags/0.15.2.tar.gz#/zig-headers-0.15.2.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

Patch2000:      2000-match-gettimeofday-libc-declaration.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  python3
BuildRequires:  go(github.com/google/btree)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(google.golang.org/protobuf)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/google/btree)
Requires:       go(golang.org/x/exp)
Requires:       go(golang.org/x/mod)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/time)
Requires:       go(google.golang.org/protobuf)

%description
This package provides the generated Go source from gVisor, including
its userspace TCP/IP network stack.

%prep
%autosetup -N -n %{_name}-%{commit_id}
tar -xf %{SOURCE1} --strip-components=1 --wildcards '*/vdso/*'
%autopatch -p1
mkdir -p %{_builddir}/vdso-headers
tar -xf %{SOURCE2} -C %{_builddir}/vdso-headers --strip-components=3 \
    --wildcards '*/lib/libc/include/*'
# Upstream's synthetic Go branch supports library imports, not runsc or its
# containerd shim: https://github.com/google/gvisor#using-go-get
rm -rf runsc sandboxexec shim tools webhook pkg/shim

%build -a
# Rebuild both embedded VDSOs, preserving the complete cross-target Go API.
headers=%{_builddir}/vdso-headers/include
for target in amd64:x86_64:x86 arm64:aarch64:aarch64; do
    IFS=: read -r goarch cpu kernel_arch <<< "$target"
    clang++ --target="$cpu-linux-musl" -fuse-ld=lld -nostdinc -ffreestanding \
        -isystem "$headers/$cpu-linux-musl" -isystem "$headers/generic-musl" \
        -isystem "$headers/$kernel_arch-linux-any" -isystem "$headers/any-linux-any" \
        -I. -O2 -std=c++11 -fPIC -fno-sanitize=all -fno-stack-protector \
        -shared -nostdlib -Wl,-soname=linux-vdso.so.1 -Wl,--hash-style=sysv \
        -Wl,--no-undefined -Wl,-Bsymbolic -Wl,-z,max-page-size=4096 \
        -Wl,-z,common-page-size=4096 -Wl,-Tvdso/vdso_$goarch.lds \
        -o pkg/sentry/loader/vdsodata/vdso_$goarch.so vdso/vdso.cc vdso/vdso_time.cc
    chmod 0644 pkg/sentry/loader/vdsodata/vdso_$goarch.so
done

%check -p
for goarch in amd64 arm64; do
    python3 vdso/check_vdso.py --check-data \
        --vdso=pkg/sentry/loader/vdsodata/vdso_$goarch.so
done
# BuildArch is noarch, so select architecture limits using the running Go tool.
if [ "$(go env GOARCH)" = riscv64 ]; then
    export GO_TEST_EXCLUDE_GLOB="%{go_riscv64_test_exclude}"
fi

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
