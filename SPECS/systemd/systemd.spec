# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# We ship a .pc file but don't want to have a dep on pkg-config. We
# strip the automatically generated dep here and instead co-own the
# directory.
%global __requires_exclude pkg-config

%global pkgdir %{_prefix}/lib/systemd
%global system_unit_dir %{pkgdir}/system
%global user_unit_dir %{pkgdir}/user
%global sysusers_dir %{_prefix}/lib/sysusers.d
%global tmpfiles_dir %{_prefix}/lib/tmpfiles.d
# If we want to enable bootstrap, change this to 1
# When bootstrap, libcryptsetup is disabled
# but auto-features causes many options to be turned on
# that depend on libcryptsetup (e.g. libcryptsetup-plugins, homed)
%bcond bootstrap 0
%if %{with bootstrap}
%global __meson_auto_features disabled
%endif
# TODO: We disable lots of stuff so if we want to enable them
#.      Please first check the spec file. Thanks. - 251
# If we want systemd-journal-remote, change this to 1
%bcond journal_remote 1
# If we have X then we can build systemd with X support
%bcond x 0
# If we want network support, change this to 1
%bcond network 1
# If we want FIDO2 key support, change this to 1
%bcond fido2 0
# I don't think we ever want to enable TPM2 support
%bcond tpm2 0
# Sorry, no docs yet
%bcond docs 0
# If we want to Unified Kernel Image then change this
%bcond ukify 1
# We don't want to run valgrind tests in CI
# Or we just don't want tests at all
%bcond valgrind 0
# We don't want eBPF support yet
%bcond bpf 0

%global base_version 262.2

Name:           systemd
Version:        %{base_version}
Release:        %autorelease
Summary:        System and service manager
License:        LGPL-2.1-or-later AND MIT AND GPL-2.0-or-later
URL:            https://systemd.io
VCS:            git:https://github.com/systemd/systemd
#!RemoteAsset:  sha256:116432ee9dce9bfef4c7da7963c6de41899ab44197f2876ee99545707a5c7c1f
Source0:        https://github.com/systemd/systemd/archive/v%{version}/%{name}-%{version}.tar.gz
# These are essential files
Source1:        systemd-user.pam
BuildSystem:    meson

BuildOption(conf):  -Dmode=release
BuildOption(conf):  -Dsbat-distro-url='%{_vendor_url}'
BuildOption(conf):  -Ddns-servers=''
BuildOption(conf):  -Dkmod=enabled
BuildOption(conf):  -Dxkbcommon=%{?with_x:enabled}%{!?with_x:disabled}
BuildOption(conf):  -Dselinux=disabled
BuildOption(conf):  -Dbpf-framework=%{?with_bpf:enabled}%{!?with_bpf:disabled}
BuildOption(conf):  -Dvmlinux-h=disabled
#BuildOption(conf):  -Dvmlinux-h-path="$VMLINUX_H_PATH"
BuildOption(conf):  -Dapparmor=disabled
BuildOption(conf):  -Dxz=enabled
BuildOption(conf):  -Dzlib=enabled
BuildOption(conf):  -Dbzip2=enabled
BuildOption(conf):  -Dlz4=enabled
BuildOption(conf):  -Dzstd=enabled
BuildOption(conf):  -Dpam=enabled
BuildOption(conf):  -Dacl=enabled
BuildOption(conf):  -Dsmack=false
BuildOption(conf):  -Dblkid=enabled
BuildOption(conf):  -Dopenssl=enabled
BuildOption(conf):  -Dp11kit=%{?with_bootstrap:disabled}%{!?with_bootstrap:enabled}
BuildOption(conf):  -Dgcrypt=disabled
BuildOption(conf):  -Dxenctrl=disabled
BuildOption(conf):  -Dglib=disabled
BuildOption(conf):  -Delfutils=enabled
BuildOption(conf):  -Dlibcryptsetup=%{?with_bootstrap:disabled}%{!?with_bootstrap:enabled}
BuildOption(conf):  -Drepart=enabled
BuildOption(conf):  -Dpwquality=enabled
BuildOption(conf):  -Dqrencode=disabled
BuildOption(conf):  -Dgnutls=enabled
BuildOption(conf):  -Dmicrohttpd=%{?with_journal_remote:enabled}%{!?with_journal_remote:disabled}
BuildOption(conf):  -Dvmspawn=%{?with_bootstrap:disabled}%{!?with_bootstrap:enabled}
BuildOption(conf):  -Dlibidn2=enabled
BuildOption(conf):  -Dnetworkd=%{?with_network:true}%{!?with_network:false}
BuildOption(conf):  -Dresolve=%{?with_network:true}%{!?with_network:false}
# Install the non-.example .network files owned by systemd-networkd-defaults.
BuildOption(conf):  -Ddefault-network=true
BuildOption(conf):  -Dnss-resolve=%{?with_network:enabled}%{!?with_network:disabled}
BuildOption(conf):  -Dntp-servers="0.pool.ntp.org 1.pool.ntp.org 2.pool.ntp.org 3.pool.ntp.org"
BuildOption(conf):  -Dlibcurl=enabled
BuildOption(conf):  -Dlibfido2=%{?with_fido2:enabled}%{!?with_fido2:disabled}
BuildOption(conf):  -Defi=true
BuildOption(conf):  -Dbootloader=enabled
BuildOption(conf):  -Dtpm2=%{?with_tpm2:enabled}%{!?with_tpm2:disabled}
BuildOption(conf):  -Dukify=%{?with_ukify:enabled}%{!?with_ukify:disabled}
BuildOption(conf):  -Dhwdb=true
BuildOption(conf):  -Dsysusers=true
# Enable only if we really want it
BuildOption(conf):  -Dstandalone-binaries=false
BuildOption(conf):  -Ddefault-kill-user-processes=false
BuildOption(conf):  -Dfirst-boot-full-preset=true
# No Tests
BuildOption(conf):  -Dtests=true
BuildOption(conf):  -Dinstall-tests=false
BuildOption(conf):  -Dnobody-user=nobody
BuildOption(conf):  -Dnobody-group=nobody
BuildOption(conf):  -Dremote=%{?with_journal_remote:enabled}%{!?with_journal_remote:disabled}
BuildOption(conf):  -Dman=%{?with_docs:enabled}%{!?with_docs:disabled}
BuildOption(conf):  -Dfallback-hostname="localhost"
BuildOption(conf):  -Ddefault-dnssec=no
BuildOption(conf):  -Ddefault-dns-over-tls=no
BuildOption(conf):  -Ddefault-mdns=no
BuildOption(conf):  -Ddefault-timeout-sec=45
BuildOption(conf):  -Ddefault-user-timeout-sec=45
BuildOption(conf):  -Dconfigfiledir=/usr/lib
BuildOption(conf):  -Doomd=true
BuildOption(conf):  -Dtty-gid=5
# If we have this then we can have BuildRequires: gettext.
BuildOption(conf):  -Dtranslations=false
BuildOption(conf):  -Dfdisk=enabled
BuildOption(conf):  -Dsysupdate=enabled
%ifarch riscv64
# Multiple Python-based ukify invocations in test-kernel-install exceed Meson's 30s default timeout on riscv64.
BuildOption(check):  --timeout-multiplier 5
%endif

#BuildRequires:  clang
BuildRequires:  coreutils
BuildRequires:  pkgconfig(libcap)
BuildRequires:  pkgconfig(blkid)
BuildRequires:  pkgconfig(pwquality)
BuildRequires:  pkgconfig(libxcrypt)
BuildRequires:  pkgconfig(pam)
BuildRequires:  pkgconfig(libselinux)
BuildRequires:  pkgconfig(audit)
%if %{without bootstrap}
BuildRequires:  pkgconfig(libcryptsetup)
%endif
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(libacl)
BuildRequires:  libblkid
BuildRequires:  xz
BuildRequires:  pkgconfig(liblzma)
BuildRequires:  pkgconfig(liblz4)
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(libidn2)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libkmod)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(gnutls)
BuildRequires:  pkgconfig(p11-kit-1)
BuildRequires:  pkgconfig(libdw)
%if %{with journal_remote}
BuildRequires:  pkgconfig(libmicrohttpd)
%endif
%if %{with x}
# Used by systemd-localed & systemd-firstboot
BuildRequires:  pkgconfig(xkbcommon)
%endif
%if %{with network}
BuildRequires:  iptables-legacy-devel
%endif
BuildRequires:  pkgconfig(bash-completion)
BuildRequires:  pkgconfig(libarchive)
%if %{with fido2}
BuildRequires:  pkgconfig(libfido2)
%endif
%if %{with tpm2}
BuildRequires:  pkgconfig(tss2-esys)
BuildRequires:  pkgconfig(tss2-rc)
BuildRequires:  pkgconfig(tss2-mu)
%endif
BuildRequires:  python3
BuildRequires:  python3dist(jinja2)
BuildRequires:  python3dist(lxml)
%if %{with docs}
BuildRequires:  pkgconfig(libxslt)
BuildRequires:  docbook-xsl
%endif
BuildRequires:  pkgconfig
BuildRequires:  gperf
BuildRequires:  gawk
%if %{with ukify}
BuildRequires:  python3dist(pefile)
# BuildRequires:  python3dist(pillow)
%endif
BuildRequires:  python3dist(pyelftools)
BuildRequires:  pkgconfig(libseccomp)
BuildRequires:  meson
%if %{with valgrind}
BuildRequires:  pkgconfig(valgrind)
%endif
%if %{with bpf}
BuildRequires:  bpftool
BuildRequires:  pkgconfig(libbpf)
%endif
BuildRequires:  system-release

Requires:       dbus
Requires(post): coreutils
Requires(post): grep
# systemd-machine-id-setup requires libssl
Requires(post): openssl
Requires(post): systemd-sysusers
Requires:       %{name}-pam = %{version}-%{release}
Requires(meta): (%{name}-rpm-macros = %{version}-%{release} if rpm-build)
Requires:       %{name}-libs = %{version}-%{release}

Provides:       systemd = %{version}-%{release}
Provides:       %{_bindir}/systemctl
Provides:       %{_bindir}/shutdown
Provides:       syslog
Provides:       systemd-units = %{version}-%{release}

%description
systemd is a system and service manager that runs as PID 1 and starts the rest
of the system. It provides aggressive parallelization capabilities, uses socket
and D-Bus activation for starting services, offers on-demand starting of
daemons, keeps track of processes using Linux control groups, maintains mount
and automount points, and implements an elaborate transactional dependency-based
service control logic. systemd supports SysV and LSB init scripts and works as a
replacement for sysvinit. Other parts of this package are a logging daemon,
utilities to control basic system configuration like the hostname, date, locale,
maintain a list of logged-in users, system accounts, runtime directories and
settings, and a logging daemons.

%package        libs
Summary:        systemd libraries
License:        LGPL-2.1-or-later AND MIT
Provides:       nss-myhostname = 0.4

%description    libs
Libraries for systemd and udev.

%package        shared
Summary:        Internal systemd shared library
License:        LGPL-2.1-or-later AND MIT

%description    shared
Internal libraries used by various systemd binaries.

%package        pam
Summary:        systemd PAM module

%description    pam
Systemd PAM module registers the session with systemd-logind.

%package        rpm-macros
Summary:        Macros that define paths and scriptlets related to systemd
BuildArch:      noarch

%description    rpm-macros
Just the definitions of rpm macros.

%package        sysusers
Summary:        systemd-sysusers program
Requires:       %{name}-shared = %{version}-%{release}

%description    sysusers
This package contains the systemd-sysusers program.

%if %{without bootstrap}
%package        cryptsetup
Summary:        systemd-cryptsetup programs

%description    cryptsetup
This package contains the systemd-cryptsetup programs.

%package        homed
Summary:        systemd-homed programs

%description    homed
This package contains the homed programs.
%endif

%package        devel
Summary:        Development headers for systemd
License:        LGPL-2.1-or-later AND MIT
Requires:       %{name}-libs = %{version}-%{release}
Requires:       pkgconfig(libkmod)
Requires:       pkgconfig(libidn2)
Requires(meta): (%{name}-rpm-macros = %{version}-%{release} if rpm-build)
Provides:       libudev-devel = %{version}

%description    devel
Development headers and auxiliary files for developing applications linking
to libudev or libsystemd.

%package        udev
Summary:        Rule-based device node and kernel event manager
License:        LGPL-2.1-or-later
Requires:       systemd = %{version}-%{release}
Requires(post): grep
Provides:       udev = %{version}
Requires:       kbd
Recommends:     kmod-libs
Recommends:     libseccomp
%{?systemd_requires}

%description    udev
This package contains systemd-udev and the rules and hardware database needed to
manage device nodes. This package is necessary on physical machines and in
virtual machines, but not in containers.

It also contains tools to manage encrypted home areas and secrets bound to the
machine, and to create or grow partitions and make file systems automatically.

%package        timesyncd
Summary:        systemd network time protocol daemon
License:        LGPL-2.1-or-later
%{?systemd_requires}

%description    timesyncd
This package provides a network time protocol daemon.

%if %{with ukify}
%package        ukify
Summary:        Tool to build Unified Kernel Images
BuildRequires:  binutils
Requires:       %{name} = %{version}-%{release}
Requires:       systemd-boot
Requires:       python3dist(pefile)
Recommends:     python3dist(zstandard)
Requires:       python3dist(cryptography)
Recommends:     python3dist(pillow)
BuildArch:      noarch

%description    ukify
This package provides ukify, a script that combines a kernel image, an initrd,
with a command line, and possibly PCR measurements and other metadata, into a
Unified Kernel Image (UKI).
%endif

%package        boot
Summary:        UEFI boot manager
Provides:       systemd-boot = %{version}-%{release}

%description    boot
systemd-boot (short: sd-boot) is a simple UEFI boot manager. It provides a
graphical menu to select the entry to boot and an editor for the kernel command
line. systemd-boot supports systems with UEFI firmware only

%package        container
Summary:        Tools for containers and VMs
Requires:       %{name} = %{version}-%{release}
Requires(post):   systemd = %{version}-%{release}
Requires(preun):  systemd = %{version}-%{release}
Requires(postun): systemd = %{version}-%{release}
License:        LGPL-2.1-or-later

%description    container
Systemd tools to spawn and manage containers and virtual machines.

This package contains systemd-nspawn, systemd-vmspawn, machinectl,
systemd-machined, and systemd-importd.

%if %{with journal_remote}
%package        journal-remote
Summary:        Tools to send journal events over the network
Requires:       %{name} = %{version}-%{release}
License:        LGPL-2.1-or-later
Provides:       %{name}-journal-gateway = %{version}-%{release}
Provides:       %{name}-journal-gateway = %{version}-%{release}

%description    journal-remote
Programs to forward journal entries over the network, using encrypted HTTP, and
to write journal files from serialized journal contents.

This package contains systemd-journal-gatewayd, systemd-journal-remote, and
systemd-journal-upload.
%endif

%if %{with network}
%package        networkd
Summary:        System daemon that manages network configurations
Requires:       %{name} = %{version}-%{release}
Recommends:     %{name}-udev = %{version}-%{release}
License:        LGPL-2.1-or-later

%description    networkd
systemd-networkd is a system service that manages networks. It detects and
configures network devices as they appear, as well as creating virtual network
devices.

%package        networkd-defaults
Summary:        Configure network interfaces with networkd by default
Requires:       %{name}-networkd = %{version}-%{release}
License:        MIT-0
BuildArch:      noarch

%description    networkd-defaults
This package contains a set of config files for systemd-networkd that cause it
to configure network interfaces by default. Note that systemd-networkd needs to
enabled for this to have any effect.

%package        resolved
Summary:        Network Name Resolution manager
Requires:       %{name} = %{version}-%{release}
Requires(posttrans): grep

%description    resolved
systemd-resolved is a system service that provides network name resolution to
local applications. It implements a caching and validating DNS/DNSSEC stub
resolver, as well as an LLMNR and MulticastDNS resolver and responder.
%endif

%package        oomd-defaults
Summary:        Configuration files for systemd-oomd
Requires:       %{name}-udev = %{version}-%{release}
License:        LGPL-2.1-or-later
BuildArch:      noarch

%description    oomd-defaults
A set of drop-in files for systemd units to enable action from systemd-oomd,
a userspace out-of-memory (OOM) killer.

%package        repart
Summary:        systemd-repart

%description    repart
This package provide systemd-repart.

%package        dissect
Summary:        systemd-dissect

%description    dissect
This package provide mount.ddi and systemd-dissect.

%package     -n kernel-install
Summary:        This package provides kernel-install tool
Requires:       kmod

%description -n kernel-install
This package provides kernel-install tool

%prep -a
%if %{with bpf}
%global find_vmlinux_h %{expand:
import functools, glob, subprocess
def cmp(a, b):
  c = subprocess.call(["rpmdev-vercmp", a, b], stdout=subprocess.DEVNULL)
  return {0:0, 11:+1, 12:-1}[c]
choices = list(glob.glob("/usr/src/kernels/*/vmlinux.h"))
assert choices
print(max(choices, key=functools.cmp_to_key(cmp)))
}

VMLINUX_H_PATH=$(%python3 -c '%find_vmlinux_h')
%endif

%build -a
# Dynamic spec generation is available for us
cp %{_vpath_builddir}/src/rpm/triggers.systemd.sh %{specpartsdir}/triggers.specpart

%install -a
# ship default policy to leave services disabled
echo 'disable *' > %{buildroot}%{pkgdir}/system-preset/99-default.preset

# Compatiblity and documentation files
touch %{buildroot}/etc/crypttab
chmod 600 %{buildroot}/etc/crypttab

# Ship editable (commented) templates in /etc/systemd by copying them
# from /usr/lib/systemd
mkdir -p %{buildroot}/etc/systemd %{buildroot}/etc/udev
for f in coredump homed journald journal-remote journal-upload logind \
         networkd oomd pstore resolved sleep system timesyncd user; do
    src=%{buildroot}%{pkgdir}/$f.conf
    dst=%{buildroot}/etc/systemd/$f.conf
    if [ -f "$src" ]; then cp -p "$src" "$dst"; else touch "$dst"; fi
done
for f in udev iocost; do
    src=%{buildroot}%{_prefix}/lib/udev/$f.conf
    dst=%{buildroot}/etc/udev/$f.conf
    if [ -f "$src" ]; then cp -p "$src" "$dst"; else touch "$dst"; fi
done

# Make sure these directories are properly owned
mkdir -p %{buildroot}%{system_unit_dir}/basic.target.wants
mkdir -p %{buildroot}%{system_unit_dir}/default.target.wants
mkdir -p %{buildroot}%{system_unit_dir}/dbus.target.wants
mkdir -p %{buildroot}%{system_unit_dir}/syslog.target.wants
mkdir -p %{buildroot}/run
mkdir -p %{buildroot}%{_localstatedir}/log
touch %{buildroot}%{_localstatedir}/log/lastlog
chmod 0664 %{buildroot}%{_localstatedir}/log/lastlog
touch %{buildroot}/run/utmp
touch %{buildroot}%{_localstatedir}/log/{w,b}tmp

# Make sure the user generators dir exists too
mkdir -p %{buildroot}%{pkgdir}/system-generators
mkdir -p %{buildroot}%{pkgdir}/user-generators

# Create new-style configuration files so that we can ghost-own them
touch %{buildroot}%{_sysconfdir}/hostname
touch %{buildroot}%{_sysconfdir}/vconsole.conf
touch %{buildroot}%{_sysconfdir}/locale.conf
touch %{buildroot}%{_sysconfdir}/machine-id
touch %{buildroot}%{_sysconfdir}/machine-info
touch %{buildroot}%{_sysconfdir}/localtime
mkdir -p %{buildroot}%{_sysconfdir}/X11/xorg.conf.d
touch %{buildroot}%{_sysconfdir}/X11/xorg.conf.d/00-keyboard.conf

# Make sure the shutdown/sleep drop-in dirs exist
mkdir -p %{buildroot}%{pkgdir}/system-shutdown/
mkdir -p %{buildroot}%{pkgdir}/system-sleep/

# Make sure modules-load.d exist for convenience
mkdir -p %{buildroot}%{_sysconfdir}/modules-load.d

# Make sure directories in /var exist
mkdir -p %{buildroot}%{_localstatedir}/lib/systemd/coredump
mkdir -p %{buildroot}%{_localstatedir}/lib/systemd/catalog
mkdir -p %{buildroot}%{_localstatedir}/lib/systemd/backlight
mkdir -p %{buildroot}%{_localstatedir}/lib/systemd/rfkill
mkdir -p %{buildroot}%{_localstatedir}/lib/systemd/linger
mkdir -p %{buildroot}%{_localstatedir}/lib/private
mkdir -p %{buildroot}%{_localstatedir}/log/private
mkdir -p %{buildroot}%{_localstatedir}/cache/private
mkdir -p %{buildroot}%{_localstatedir}/lib/private/systemd/journal-upload
mkdir -p %{buildroot}%{_localstatedir}/lib/systemd/timesync
ln -s ../private/systemd/journal-upload %{buildroot}%{_localstatedir}/lib/systemd/journal-upload
mkdir -p %{buildroot}%{_localstatedir}/log/journal
touch %{buildroot}%{_localstatedir}/lib/systemd/catalog/database
touch %{buildroot}%{_sysconfdir}/udev/hwdb.bin
touch %{buildroot}%{_localstatedir}/lib/systemd/random-seed
touch %{buildroot}%{_localstatedir}/lib/systemd/timesync/clock
%if %{with journal_remote}
touch %{buildroot}%{_localstatedir}/lib/private/systemd/journal-upload/state
%endif

install -m 0644 -t %{buildroot}%{_prefix}/lib/pam.d/ %{SOURCE1}

# Remove unwanted README
rm -f %{buildroot}%{_sysconfdir}/init.d/README
# Disable sshd_config.d/20-systemd-userdb.conf
# See https://github.com/systemd/systemd/issues/33648
rm %{buildroot}/etc/ssh/sshd_config.d/20-systemd-userdb.conf
mv %{buildroot}/usr/lib/tmpfiles.d/20-systemd-userdb.conf{,.example}

%post
systemd-machine-id-setup &>/dev/null || :

[ $1 -eq 1 ] || exit 0

# create /var/log/journal only on initial installation,
# and only if it's writable (it won't be in rpm-ostree).
[ -w %{_localstatedir} ] && mkdir -p %{_localstatedir}/log/journal

[ -w %{_localstatedir} ] && journalctl --update-catalog || :
systemd-sysusers || :
systemd-tmpfiles --create &>/dev/null || :

# We reset the enablement of all services upon initial installation
# This will fix up enablement of any preset services that got installed
# before systemd due to rpm ordering problems:
# We also do this for user units.
systemctl preset-all &>/dev/null || :
systemctl --global preset-all &>/dev/null || :

%posttrans
if [ $1 -ge 2 ]; then
  [ -w %{_localstatedir} ] && journalctl --update-catalog || :

  systemctl daemon-reexec || :

  systemd-tmpfiles --create &>/dev/null || :
fi

%systemd_posttrans_with_restart systemd-hostnamed.service systemd-journald.service systemd-localed.service systemd-userdbd.service

# FIXME: systemd-logind.service is excluded (https://github.com/systemd/systemd/pull/17558)

# This is the expanded form of %%systemd_user_daemon_reexec. We
# can't use the macro because we define it ourselves.
if [ $1 -ge 2 ] && [ -x "/usr/lib/systemd/systemd-update-helper" ]; then
    # Package upgrade, not uninstall
    /usr/lib/systemd/systemd-update-helper user-reexec || :
fi

%global udev_services %{shrink:
                        cryptsetup-pre.target
                        cryptsetup.target
                        hibernate.target
                        hybrid-sleep.target
                        initrd-cleanup.service
                        initrd-fs.target
                        initrd-parse-etc.service
                        initrd-root-device.target
                        initrd-root-fs.target
                        initrd-switch-root.service
                        initrd-switch-root.target
                        initrd-udevadm-cleanup-db.service
                        initrd-usr-fs.target
                        initrd.target
                        integritysetup-pre.target
                        integritysetup.target
                        kmod-static-nodes.service
                        proc-sys-fs-binfmt_misc.automount
                        proc-sys-fs-binfmt_misc.mount
                        quotaon-root.service
                        quotaon@.service
                        remote-cryptsetup.target
                        remote-veritysetup.target
                        sleep.target
                        suspend-then-hibernate.target
                        suspend.target
                        system-systemd\x2dcryptsetup.slice
                        system-systemd\x2dveritysetup.slice
                        systemd-backlight@.service
                        systemd-binfmt.service
                        systemd-bless-boot.service
                        systemd-bsod.service
                        systemd-coredump.socket
                        systemd-coredump@.service
                        systemd-fsck-root.service
                        systemd-fsck@.service
                        systemd-growfs-root.service
                        systemd-growfs@.service
                        systemd-hibernate-clear.service
                        systemd-hibernate-resume.service
                        systemd-hibernate.service
                        systemd-hwdb-update.service
                        systemd-hybrid-sleep.service
                        systemd-modules-load.service
                        systemd-oomd.service
                        systemd-oomd.socket
                        systemd-pcrextend.socket
                        systemd-pcrextend@.service
                        systemd-pcrfs-root.service
                        systemd-pcrfs@.service
                        systemd-pcrlock-file-system.service
                        systemd-pcrlock-firmware-code.service
                        systemd-pcrlock-firmware-config.service
                        systemd-pcrlock-machine-id.service
                        systemd-pcrlock-make-policy.service
                        systemd-pcrlock-secureboot-authority.service
                        systemd-pcrlock-secureboot-policy.service
                        systemd-pcrlock.socket
                        systemd-pcrlock@.service
                        systemd-pcrmachine.service
                        systemd-pcrphase-initrd.service
                        systemd-pcrphase-sysinit.service
                        systemd-pcrphase.service
                        systemd-pstore.service
                        systemd-quotacheck-root.service
                        systemd-quotacheck@.service
                        systemd-random-seed.service
                        systemd-remount-fs.service
                        systemd-rfkill.service
                        systemd-rfkill.socket
                        systemd-suspend-then-hibernate.service
                        systemd-suspend.service
                        systemd-sysctl.service
                        systemd-tmpfiles-setup-dev-early.service
                        systemd-tmpfiles-setup-dev.service
                        systemd-udev-load-credentials.service
                        systemd-udev-settle.service
                        systemd-udev-trigger.service
                        systemd-udevd-control.socket
                        systemd-udevd-kernel.socket
                        systemd-udevd.service
                        systemd-vconsole-setup.service
                        systemd-volatile-root.service
                        veritysetup-pre.target
                        veritysetup.target
                       }

%post udev
systemd-hwdb update &>/dev/null

%systemd_post %udev_services
# Try to save the random seed, but don't complain if /dev/urandom is unavailable
/usr/lib/systemd/systemd-random-seed save 2>&1 | \
    grep -v 'Failed to open /dev/urandom' || :

%preun udev
%systemd_preun %udev_services
%posttrans udev
# Restart some services.
# Others are either oneshot services, or sockets, and restarting them causes issues (#1378974)
%systemd_posttrans_with_restart systemd-udevd.service systemd-oomd.service

%global container_services %{shrink:
                             machines.target
                             systemd-machined.service
                             systemd-machined.socket
                             systemd-portabled.service
                             %{!?with_bootstrap:systemd-importd.service systemd-importd.socket}
                            }

%post container
%systemd_post %container_services

%preun container
%systemd_preun %container_services

%posttrans container
%systemd_posttrans_with_restart systemd-machined.service systemd-portabled.service

%global timesyncd_units %{shrink:
                          systemd-time-wait-sync.service
                          systemd-timedated.service
                          systemd-timesyncd.service
                         }

%post timesyncd
%systemd_post %timesyncd_units
%preun timesyncd
%systemd_preun %timesyncd_units
%posttrans timesyncd
%systemd_posttrans_with_restart systemd-timedated.service systemd-timesyncd.service

%if %{with journal_remote}
%global journal_remote_units_restart systemd-journal-gatewayd.service systemd-journal-remote.service systemd-journal-upload.service
%global journal_remote_units_norestart systemd-journal-gatewayd.socket systemd-journal-remote.socket
%post journal-remote
%systemd_post %journal_remote_units_restart %journal_remote_units_norestart

%preun journal-remote
%systemd_preun %journal_remote_units_restart %journal_remote_units_norestart

%posttrans journal-remote
%systemd_posttrans_with_restart %journal_remote_units_restart
%endif

%if %{with network}
%global networkd_services %{shrink:
                            systemd-networkd.service
                            systemd-networkd.socket
                            systemd-networkd-wait-online.service
                            systemd-network-generator.service
                           }

%post networkd
%systemd_post %networkd_services

%preun networkd
%systemd_preun %networkd_services
%posttrans networkd
%systemd_posttrans_with_restart systemd-networkd.service

%post resolved
[ $1 -eq 1 ] || exit 0
# Initial installation

touch %{_localstatedir}/lib/rpm-state/systemd-resolved.initial-installation


%systemd_post systemd-resolved.service

%preun resolved
%systemd_preun systemd-resolved.service
if [ $1 -eq 0 ] ; then
        if [ -L /etc/resolv.conf ] && \
            realpath /etc/resolv.conf | grep ^/run/systemd/resolve/; then
                rm -f /etc/resolv.conf # no longer useful
                # if network manager is enabled, move to it instead
                [ -f /run/NetworkManager/resolv.conf ] && \
                systemctl -q is-enabled NetworkManager.service &>/dev/null && \
                    ln -fsv ../run/NetworkManager/resolv.conf /etc/resolv.conf
        fi
fi

%posttrans resolved
%systemd_posttrans_with_restart systemd-resolved.service
[ -e %{_localstatedir}/lib/rpm-state/systemd-resolved.initial-installation ] || exit 0
rm %{_localstatedir}/lib/rpm-state/systemd-resolved.initial-installation
# Initial installation

# Create /etc/resolv.conf symlink.
#
# We would also create it using tmpfiles, but let's do this here too
# before NetworkManager gets a chance. (systemd-tmpfiles invocation
# above does not do this, because the line is marked with ! and
# tmpfiles is invoked without --boot in the scriptlet.)
#
# *Create* the symlink if nothing is present yet.
#
# *Override* the symlink if systemd is running. Don't do it if systemd
# is not running, because that will immediately break DNS resolution,
# since systemd-resolved is also not running
#
# Also don't create the symlink to the stub when the stub is disabled (#1891847 again).
if systemctl -q is-enabled systemd-resolved.service &>/dev/null &&
   ! systemd-analyze cat-config systemd/resolved.conf 2>/dev/null |
        grep -iqE '^DNSStubListener\s*=\s*(no?|false|0|off)\s*$'; then

  if ! test -e /etc/resolv.conf && ! test -L /etc/resolv.conf; then
    ln -sv ../run/systemd/resolve/stub-resolv.conf /etc/resolv.conf || :
  elif test -d /run/systemd/system/ &&
     ! mountpoint /etc/resolv.conf &>/dev/null; then
    ln -fsv ../run/systemd/resolve/stub-resolv.conf /etc/resolv.conf || :
  fi
fi
%endif

%if %{without bootstrap}
%post homed
%systemd_post systemd-homed.service

%preun homed
%systemd_preun systemd-homed.service

%postun homed
%systemd_postun_with_restart systemd-homed.service
%endif

%files
%license LICENSE.GPL2 LICENSES/*.txt
%doc README.md
%exclude %{_docdir}/systemd/LICENSE*
%doc %{_prefix}/lib/modprobe.d/README
%doc %{_prefix}/lib/sysctl.d/README
%doc %{tmpfiles_dir}/README
%doc %{_docdir}/systemd/ENVIRONMENT.md
%doc %{_docdir}/systemd/NEWS
%doc %{_docdir}/systemd/README
%doc %{_docdir}/systemd/README.logs
%doc %{_docdir}/systemd/TRANSIENT-SETTINGS.md
%doc %{_docdir}/systemd/UIDS-GIDS.md
%ghost %dir %attr(0755,-,-) /etc/systemd/system/basic.target.wants
%ghost %dir %attr(0755,-,-) /etc/systemd/system/default.target.wants
%ghost %dir %attr(0755,-,-) /etc/systemd/system/multi-user.target.wants
%ghost %dir %attr(0755,-,-) /etc/systemd/system/sockets.target.wants
%ghost %dir %attr(0755,-,-) /etc/systemd/system/sysinit.target.wants
%config(noreplace) %{_sysconfdir}/systemd/journald.conf
%config(noreplace) %{_sysconfdir}/systemd/logind.conf
%config(noreplace) %{_sysconfdir}/systemd/system.conf
%config(noreplace) %{_sysconfdir}/systemd/user.conf
%{_prefix}/lib/sysctl.d/50-*
%{tmpfiles_dir}/20-*
%{tmpfiles_dir}/credstore.conf
%{tmpfiles_dir}/etc.conf
%{tmpfiles_dir}/home.conf
%{tmpfiles_dir}/journal-nocow.conf
%{tmpfiles_dir}/legacy.conf
%{tmpfiles_dir}/portables.conf
%{tmpfiles_dir}/provision.conf
%{tmpfiles_dir}/root.conf
%{tmpfiles_dir}/static-nodes-permissions.conf
%{tmpfiles_dir}/systemd-nologin.conf
%{tmpfiles_dir}/systemd-pstore.conf
%{tmpfiles_dir}/systemd-tmp.conf
%{tmpfiles_dir}/systemd.conf
%{tmpfiles_dir}/tmp.conf
%{tmpfiles_dir}/var.conf
%{tmpfiles_dir}/x11.conf
%{bash_completions_dir}/busctl
%{bash_completions_dir}/coredumpctl
%{bash_completions_dir}/hostnamectl
%{bash_completions_dir}/journalctl
%{bash_completions_dir}/localectl
%{bash_completions_dir}/loginctl
%{bash_completions_dir}/oomctl
%{bash_completions_dir}/portablectl
%{bash_completions_dir}/run0
%{bash_completions_dir}/storagectl
%{bash_completions_dir}/systemctl
%{bash_completions_dir}/systemd-analyze
%{bash_completions_dir}/systemd-cat
%{bash_completions_dir}/systemd-cgls
%{bash_completions_dir}/systemd-cgtop
%{bash_completions_dir}/systemd-confext
%{bash_completions_dir}/systemd-creds
%{bash_completions_dir}/systemd-delta
%{bash_completions_dir}/systemd-detect-virt
%{bash_completions_dir}/systemd-id128
%{bash_completions_dir}/systemd-path
%{bash_completions_dir}/systemd-run
%{bash_completions_dir}/systemd-sysext
%{bash_completions_dir}/systemd-sysinstall
%{bash_completions_dir}/systemd-sysupdate
%{bash_completions_dir}/systemd-vpick
%{bash_completions_dir}/userdbctl
%{bash_completions_dir}/varlinkctl
%if %{with bpf}
%{bash_completions_dir}/systemd-bpf
%endif
%{_datadir}/factory/etc/issue
%{_datadir}/factory/etc/locale.conf
%{_datadir}/factory/etc/nsswitch.conf
%{_datadir}/factory/etc/pam.d/*
%{_datadir}/mime/packages/io.systemd.xml
%{_bindir}/busctl
%{_bindir}/coredumpctl
%{_bindir}/halt
%{_bindir}/hostnamectl
%{_bindir}/init
%{_bindir}/journalctl
%{_bindir}/localectl
%{_bindir}/loginctl
%{_bindir}/mount.storage
%{_bindir}/oomctl
%{_bindir}/poweroff
%{_bindir}/reboot
%{_bindir}/run0
%{_bindir}/shutdown
%{_bindir}/storagectl
%{_bindir}/systemctl
%{_bindir}/systemd-ac-power
%{_bindir}/systemd-analyze
%{_bindir}/systemd-ask-password
%{_bindir}/systemd-cat
%{_bindir}/systemd-cgls
%{_bindir}/systemd-cgtop
%{_bindir}/systemd-confext
%{_bindir}/systemd-creds
%{_bindir}/systemd-delta
%{_bindir}/systemd-detect-virt
%{_bindir}/systemd-escape
%{_bindir}/systemd-firstboot
%{_bindir}/systemd-id128
%{_bindir}/systemd-inhibit
%{_bindir}/systemd-machine-id-setup
%{_bindir}/systemd-mount
%{_bindir}/systemd-mute-console
%{_bindir}/systemd-notify
%{_bindir}/systemd-path
%{_bindir}/systemd-pty-forward
%{_bindir}/systemd-run
%{_bindir}/systemd-socket-activate
%{_bindir}/systemd-stdio-bridge
%{_bindir}/systemd-sysext
%{_bindir}/systemd-sysinstall
%{_bindir}/systemd-tmpfiles
%{_bindir}/systemd-tty-ask-password-agent
%{_bindir}/systemd-umount
%{_bindir}/systemd-vpick
%{_bindir}/timedatectl
%{_bindir}/userdbctl
%{_bindir}/varlinkctl
%if %{with bpf}
%{_bindir}/systemd-bpf
%endif
%{_prefix}/lib/pam.d/systemd-*
%dir %{_datadir}/dbus-1/system-services
%{_datadir}/dbus-1/system-services/org.freedesktop.hostname1.service
%{_datadir}/dbus-1/system-services/org.freedesktop.locale1.service
%{_datadir}/dbus-1/system-services/org.freedesktop.login1.service
%{_datadir}/dbus-1/system-services/org.freedesktop.oom1.service
%{_datadir}/dbus-1/system-services/org.freedesktop.systemd1.service
%{_datadir}/dbus-1/system-services/org.freedesktop.timedate1.service
%dir %{_datadir}/dbus-1/system.d
%{_datadir}/dbus-1/system.d/org.freedesktop.hostname1.conf
%{_datadir}/dbus-1/system.d/org.freedesktop.locale1.conf
%{_datadir}/dbus-1/system.d/org.freedesktop.login1.conf
%{_datadir}/dbus-1/system.d/org.freedesktop.oom1.conf
%{_datadir}/dbus-1/system.d/org.freedesktop.systemd1.conf
%{_datadir}/dbus-1/system.d/org.freedesktop.timedate1.conf
%dir %{_datadir}/polkit-1/actions
%{_datadir}/polkit-1/actions/io.systemd.ask-password.policy
%{_datadir}/polkit-1/actions/io.systemd.credentials.policy
%{_datadir}/polkit-1/actions/io.systemd.imds.policy
%{_datadir}/polkit-1/actions/io.systemd.mount-file-system.policy
%{_datadir}/polkit-1/actions/io.systemd.namespace-resource.policy
%{_datadir}/polkit-1/actions/io.systemd.storage.policy
%{_datadir}/polkit-1/actions/io.systemd.sysinstall.policy
%{_datadir}/polkit-1/actions/org.freedesktop.hostname1.policy
%{_datadir}/polkit-1/actions/org.freedesktop.locale1.policy
%{_datadir}/polkit-1/actions/org.freedesktop.login1.policy
%{_datadir}/polkit-1/actions/org.freedesktop.systemd1.policy
%{_datadir}/polkit-1/actions/org.freedesktop.timedate1.policy
%if %{without bootstrap}
%{_datadir}/polkit-1/rules.d/10-systemd-logind-root-ignore-inhibitors.rules.example
%{_datadir}/polkit-1/rules.d/empower.rules
%endif
%dir %{_datadir}/dbus-1/services
%{_datadir}/dbus-1/services/org.freedesktop.systemd1.service
%dir %{_datadir}/systemd
%{_datadir}/systemd/kbd-model-map
%{_datadir}/systemd/language-fallback-map
%dir %{zsh_completions_dir}
%{zsh_completions_dir}/_busctl
%{zsh_completions_dir}/_coredumpctl
%{zsh_completions_dir}/_hostnamectl
%{zsh_completions_dir}/_journalctl
%{zsh_completions_dir}/_localectl
%{zsh_completions_dir}/_loginctl
%{zsh_completions_dir}/_oomctl
%{zsh_completions_dir}/_run0
%{zsh_completions_dir}/_sd_bus_address
%{zsh_completions_dir}/_sd_hosts_or_user_at_host
%{zsh_completions_dir}/_sd_machines
%{zsh_completions_dir}/_sd_outputmodes
%{zsh_completions_dir}/_sd_unit_files
%{zsh_completions_dir}/_storagectl
%{zsh_completions_dir}/_systemctl
%{zsh_completions_dir}/_systemd
%{zsh_completions_dir}/_systemd-analyze
%{zsh_completions_dir}/_systemd-delta
%{zsh_completions_dir}/_systemd-id128
%{zsh_completions_dir}/_systemd-inhibit
%{zsh_completions_dir}/_systemd-path
%{zsh_completions_dir}/_systemd-run
%{zsh_completions_dir}/_systemd-sysinstall
# Upstream moves systemd-sysupdate into pkgdir but still ships completion.
%{zsh_completions_dir}/_systemd-sysupdate
%{zsh_completions_dir}/_systemd-tmpfiles
%{zsh_completions_dir}/_timedatectl
%{zsh_completions_dir}/_userdbctl
%{zsh_completions_dir}/_varlinkctl
%{_datadir}/user-tmpfiles.d/20-systemd-varlink.conf
%if %{with bpf}
%{zsh_completions_dir}/_systemd-bpf
%endif
%{system_unit_dir}/
%dir %{pkgdir}
%dir %{pkgdir}/network
%dir %{pkgdir}/catalog
%{pkgdir}/catalog/systemd.catalog
%{pkgdir}/catalog/systemd.*.catalog
%{pkgdir}/coredump.conf
%{pkgdir}/import-pubring.pgp
%{pkgdir}/initrd-preset/90-systemd.preset
%{pkgdir}/initrd-preset/99-default.preset
%{pkgdir}/journal-upload.conf
%{pkgdir}/journald.conf
%{pkgdir}/logind.conf
%{pkgdir}/oomd.conf
%{pkgdir}/profile.d/70-systemd-shell-extra.sh
%{pkgdir}/profile.d/80-systemd-osc-context.sh
%{pkgdir}/pstore.conf
%{pkgdir}/resolv.conf
%{pkgdir}/resolved.conf
%{pkgdir}/sleep.conf
%{pkgdir}/ssh_config.d/20-systemd-ssh-proxy.conf
%{pkgdir}/sshd_config.d/20-systemd-userdb.conf
%{pkgdir}/system-environment-generators
%{pkgdir}/system-generators/systemd-bless-boot-generator
%{pkgdir}/system-generators/systemd-clonesetup-generator
%{pkgdir}/system-generators/systemd-cryptsetup-generator
%{pkgdir}/system-generators/systemd-debug-generator
%{pkgdir}/system-generators/systemd-factory-reset-generator
%{pkgdir}/system-generators/systemd-fstab-generator
%{pkgdir}/system-generators/systemd-getty-generator
%{pkgdir}/system-generators/systemd-gpt-auto-generator
%{pkgdir}/system-generators/systemd-hibernate-resume-generator
%{pkgdir}/system-generators/systemd-imds-generator
%{pkgdir}/system-generators/systemd-integritysetup-generator
%{pkgdir}/system-generators/systemd-run-generator
%{pkgdir}/system-generators/systemd-ssh-generator
%{pkgdir}/system-generators/systemd-system-update-generator
%{pkgdir}/system-generators/systemd-veritysetup-generator
%{pkgdir}/system-preset/90-systemd.preset
%{pkgdir}/system-preset/99-default.preset
%{pkgdir}/system-shutdown
%{pkgdir}/system-sleep
%{pkgdir}/system.conf
%{pkgdir}/systemd
%{pkgdir}/systemd-backlight
%{pkgdir}/systemd-battery-check
%{pkgdir}/systemd-binfmt
%{pkgdir}/systemd-bless-boot
%{pkgdir}/systemd-boot-check-no-failures
%{pkgdir}/systemd-clonesetup
%{pkgdir}/systemd-coredump
%{pkgdir}/systemd-executor
%{pkgdir}/systemd-factory-reset
%{pkgdir}/systemd-fsck
%{pkgdir}/systemd-growfs
%{pkgdir}/systemd-hibernate-resume
%{pkgdir}/systemd-hostnamed
%{pkgdir}/systemd-imds
%{pkgdir}/systemd-imdsd
%{pkgdir}/systemd-integritysetup
%{pkgdir}/systemd-journald
%{pkgdir}/systemd-keyutil
%{pkgdir}/systemd-localed
%{pkgdir}/systemd-logind
%{pkgdir}/systemd-makefs
%{pkgdir}/systemd-modules-load
%{pkgdir}/systemd-mountfsd
%{pkgdir}/systemd-mountwork
%{pkgdir}/systemd-nsresourced
%{pkgdir}/systemd-nsresourcework
%{pkgdir}/systemd-oomd
%{pkgdir}/systemd-pstore
%{pkgdir}/systemd-quotacheck
%{pkgdir}/systemd-random-seed
%{pkgdir}/systemd-remount-fs
%{pkgdir}/systemd-reply-password
%{pkgdir}/systemd-report
%{pkgdir}/systemd-report-basic
%{pkgdir}/systemd-report-cgroup
%{pkgdir}/systemd-report-files
%{pkgdir}/systemd-report-sign-plain
%{pkgdir}/systemd-report-sign-tsm
%{pkgdir}/systemd-rfkill
%{pkgdir}/systemd-sbsign
%{pkgdir}/systemd-shutdown
%{pkgdir}/systemd-sleep
%{pkgdir}/systemd-socket-proxyd
%{pkgdir}/systemd-ssh-issue
%{pkgdir}/systemd-ssh-proxy
%{pkgdir}/systemd-storage-block
%{pkgdir}/systemd-storage-fs
%{pkgdir}/systemd-storagetm
%{pkgdir}/systemd-sulogin-shell
%{pkgdir}/systemd-sysctl
%{pkgdir}/systemd-sysroot-fstab-check
%{pkgdir}/systemd-sysupdate
%{pkgdir}/systemd-update-done
%{pkgdir}/systemd-update-helper
%{pkgdir}/systemd-update-utmp
%{pkgdir}/systemd-user-runtime-dir
%{pkgdir}/systemd-user-sessions
%{pkgdir}/systemd-userdbd
%{pkgdir}/systemd-userwork
%{pkgdir}/systemd-validatefs
%{pkgdir}/systemd-vconsole-setup
%{pkgdir}/systemd-veritysetup
%{pkgdir}/systemd-volatile-root
%{pkgdir}/systemd-xdg-autostart-condition
%{pkgdir}/user-environment-generators/30-systemd-environment-d-generator
%{pkgdir}/user-generators/systemd-xdg-autostart-generator
%{pkgdir}/user-preset/90-systemd.preset
%{pkgdir}/user.conf
%{user_unit_dir}/app.slice
%{user_unit_dir}/background.slice
%{user_unit_dir}/basic.target
%{user_unit_dir}/bluetooth.target
%{user_unit_dir}/capsule@.target
%{user_unit_dir}/default.target
%{user_unit_dir}/exit.target
%{user_unit_dir}/graphical-session-pre.target
%{user_unit_dir}/graphical-session.target
%{user_unit_dir}/machine.slice
%{user_unit_dir}/paths.target
%{user_unit_dir}/printer.target
%{user_unit_dir}/session.slice
%{user_unit_dir}/shutdown.target
%{user_unit_dir}/smartcard.target
%{user_unit_dir}/systemd-storage-fs@.service
%{user_unit_dir}/systemd-storage-fs.socket
%{user_unit_dir}/sockets.target
%{user_unit_dir}/sockets.target.wants/systemd-ask-password.socket
%{user_unit_dir}/sockets.target.wants/systemd-storage-fs.socket
%{user_unit_dir}/sound.target
%{user_unit_dir}/systemd-journalctl@.service
%{user_unit_dir}/systemd-journalctl.socket
%{user_unit_dir}/sockets.target.wants/systemd-journalctl.socket
%{user_unit_dir}/systemd-ask-password.socket
%{user_unit_dir}/systemd-ask-password@.service
%{user_unit_dir}/systemd-exit.service
%{user_unit_dir}/systemd-tmpfiles-clean.service
%{user_unit_dir}/systemd-tmpfiles-clean.timer
%{user_unit_dir}/systemd-tmpfiles-setup.service
%{user_unit_dir}/timers.target
%{user_unit_dir}/xdg-desktop-autostart.target

%exclude %{system_unit_dir}/systemd-homed*
%exclude %{system_unit_dir}/systemd-network*
%exclude %{system_unit_dir}/systemd-resolved*
%{_rundir}/utmp
%{_prefix}/lib/environment.d/99-environment.conf
%{_sysconfdir}/ssh/ssh_config.d/20-systemd-ssh-proxy.conf
%{_sysconfdir}/profile.d/70-systemd-shell-extra.sh
%{_sysconfdir}/profile.d/80-systemd-osc-context.sh
%{_sysconfdir}/X11/xinit/xinitrc.d/50-systemd-user.sh
%{_localstatedir}/lib/systemd/catalog/database
%{_localstatedir}/log/btmp
%{_localstatedir}/log/lastlog
%{_localstatedir}/log/wtmp
%{_sysconfdir}/xdg/systemd/user
%ghost /etc/hostname
%ghost /etc/locale.conf
%ghost /etc/localtime
%ghost /etc/machine-id
%ghost /etc/machine-info
%ghost /etc/vconsole.conf
%ghost /etc/X11/xorg.conf.d/00-keyboard.conf
%ghost /etc/crypttab
%dir %{_sysconfdir}/modules-load.d
# We still got some files installed even if certain features are disabled
%if %{without network}
%exclude %{_sysconfdir}/systemd/networkd.conf
%exclude %{_sysconfdir}/systemd/resolved.conf
%endif
%if %{without journal_remote}
%exclude %{_sysconfdir}/systemd/journal-remote.conf
%exclude %{_sysconfdir}/systemd/journal-upload.conf
%exclude %{_localstatedir}/lib/systemd/journal-upload
%endif
%if %{with journal_remote}
%exclude %{system_unit_dir}/systemd-journal-gatewayd.service
%exclude %{system_unit_dir}/systemd-journal-gatewayd.socket
%exclude %{system_unit_dir}/systemd-journal-remote.service
%exclude %{system_unit_dir}/systemd-journal-remote.socket
%exclude %{system_unit_dir}/systemd-journal-upload.service
%endif
%exclude %{system_unit_dir}/systemd-boot-update.service
%exclude %{system_unit_dir}/systemd-boot-clear-sysfail.service
%exclude %{system_unit_dir}/systemd-boot-random-seed.service
%exclude %{system_unit_dir}/sysinit.target.wants/systemd-boot-random-seed.service
%exclude %{system_unit_dir}/systemd-bootctl.socket
%exclude %{system_unit_dir}/systemd-bootctl@.service
%exclude %{system_unit_dir}/sockets.target.wants/systemd-bootctl.socket
%exclude %{system_unit_dir}/systemd-sysupdate-notify-bootctl.socket
%exclude %{system_unit_dir}/systemd-sysupdate-notify-bootctl@.service
%exclude %{system_unit_dir}/systemd-repart.service
%exclude %{system_unit_dir}/systemd-repart.socket
%exclude %{system_unit_dir}/systemd-repart@.service
%exclude %{system_unit_dir}/initrd-root-fs.target.wants/systemd-repart.service
%exclude %{system_unit_dir}/sockets.target.wants/systemd-repart.socket
%exclude %{system_unit_dir}/sysinit.target.wants/systemd-repart.service
%exclude %{system_unit_dir}/initrd-udevadm-cleanup-db.service
%exclude %{system_unit_dir}/systemd-hwdb-update.service
%exclude %{system_unit_dir}/systemd-udev-load-credentials.service
%exclude %{system_unit_dir}/systemd-udev-settle.service
%exclude %{system_unit_dir}/systemd-udev-trigger.service
%exclude %{system_unit_dir}/systemd-udevd-control.socket
%exclude %{system_unit_dir}/systemd-udevd-kernel.socket
%exclude %{system_unit_dir}/systemd-udevd-varlink.socket
%exclude %{system_unit_dir}/systemd-udevd.service
%exclude %{system_unit_dir}/sockets.target.wants/systemd-udevd-kernel.socket
%exclude %{system_unit_dir}/sockets.target.wants/systemd-udevd-varlink.socket
%exclude %{system_unit_dir}/sysinit.target.wants/systemd-hwdb-update.service
%exclude %{system_unit_dir}/sysinit.target.wants/systemd-udev-trigger.service
%exclude %{system_unit_dir}/sysinit.target.wants/systemd-udevd.service
%exclude %{system_unit_dir}/systemd-loop@.service
%exclude %{system_unit_dir}/machines.target
%exclude %{system_unit_dir}/dbus-org.freedesktop.machine1.service
%exclude %{system_unit_dir}/dbus-org.freedesktop.portable1.service
%exclude %{system_unit_dir}/systemd-machined.service
%exclude %{system_unit_dir}/systemd-machined.socket
%exclude %{system_unit_dir}/sockets.target.wants/systemd-machined.socket
%exclude %{system_unit_dir}/systemd-portabled.service
%exclude %{system_unit_dir}/systemd-nspawn@.service
%if %{without bootstrap}
%exclude %{system_unit_dir}/dbus-org.freedesktop.import1.service
%exclude %{system_unit_dir}/systemd-importd.service
%exclude %{system_unit_dir}/systemd-importd.socket
%exclude %{system_unit_dir}/sockets.target.wants/systemd-importd.socket
%exclude %{system_unit_dir}/systemd-vmspawn@.service
%exclude %{system_unit_dir}/systemd-cryptenroll-firstboot.service
%exclude %{system_unit_dir}/systemd-cryptenroll.socket
%exclude %{system_unit_dir}/systemd-cryptenroll@.service
%exclude %{system_unit_dir}/initrd.target.wants/systemd-cryptenroll-firstboot.service
%exclude %{system_unit_dir}/sockets.target.wants/systemd-cryptenroll.socket
%endif
%exclude %{system_unit_dir}/systemd-sysusers.service
%exclude %{system_unit_dir}/sysinit.target.wants/systemd-sysusers.service
%exclude %{system_unit_dir}/dbus-org.freedesktop.timedate1.service
%exclude %{system_unit_dir}/systemd-time-wait-sync.service
%exclude %{system_unit_dir}/systemd-timedated.service
%exclude %{system_unit_dir}/systemd-timesyncd.service
%exclude %{_datadir}/dbus-1/system-services/org.freedesktop.timedate1.service
%exclude %{_datadir}/dbus-1/system.d/org.freedesktop.timedate1.conf
%exclude %{_datadir}/polkit-1/actions/org.freedesktop.timedate1.policy
%exclude %{bash_completions_dir}/bootctl
%exclude %{zsh_completions_dir}/_bootctl

%files -n kernel-install
%{_bindir}/kernel-install
%{_prefix}/lib/kernel/install.conf
%{_prefix}/lib/kernel/install.d/50-depmod.install
%{_prefix}/lib/kernel/install.d/90-loaderentry.install
%{_prefix}/lib/kernel/install.d/90-uki-copy.install
%{zsh_completions_dir}/_kernel-install
%{bash_completions_dir}/kernel-install

%files libs
%license LICENSE.LGPL2.1
%{_libdir}/libnss_myhostname.so.2*
%{_libdir}/libnss_mymachines.so.2*
%{_libdir}/libnss_systemd.so.2*
%{_libdir}/libsystemd.so.0*

%files shared
%license LICENSE.LGPL2.1
%license LICENSES/MIT.txt
%dir %{_libdir}/systemd
%{_libdir}/systemd/*

%files pam
%{_libdir}/security/*.so

%files rpm-macros
%{_rpmmacrodir}/macros.systemd

%files repart
%{_bindir}/systemd-repart
%dir %{pkgdir}
%dir %{pkgdir}/repart
%{pkgdir}/repart/definitions/confext.repart.d/10-root.conf
%{pkgdir}/repart/definitions/confext.repart.d/20-root-verity.conf
%{pkgdir}/repart/definitions/confext.repart.d/30-root-verity-sig.conf
%{pkgdir}/repart/definitions/portable.repart.d/10-root.conf
%{pkgdir}/repart/definitions/portable.repart.d/20-root-verity.conf
%{pkgdir}/repart/definitions/portable.repart.d/30-root-verity-sig.conf
%{pkgdir}/repart/definitions/sysext.repart.d/10-root.conf
%{pkgdir}/repart/definitions/sysext.repart.d/20-root-verity.conf
%{pkgdir}/repart/definitions/sysext.repart.d/30-root-verity-sig.conf
%dir %{_datadir}/polkit-1/actions
%{_datadir}/polkit-1/actions/io.systemd.sysext.policy
%{system_unit_dir}/systemd-repart.service
%{system_unit_dir}/systemd-repart.socket
%{system_unit_dir}/systemd-repart@.service
%{system_unit_dir}/initrd-root-fs.target.wants/systemd-repart.service
%{system_unit_dir}/sockets.target.wants/systemd-repart.socket
%{system_unit_dir}/sysinit.target.wants/systemd-repart.service

%files dissect
%{_bindir}/mount.ddi
%{_bindir}/mount.mstack
%{_bindir}/systemd-dissect
%{_bindir}/systemd-mstack
%{bash_completions_dir}/systemd-dissect
%{system_unit_dir}/systemd-loop@.service

%files sysusers
%{_bindir}/systemd-sysusers
%doc %{sysusers_dir}/README
%{sysusers_dir}/basic.conf
%{sysusers_dir}/systemd-coredump.conf
%{sysusers_dir}/systemd-imds.conf
%{sysusers_dir}/systemd-journal.conf
%{sysusers_dir}/systemd-oom.conf
%if %{with docs}
%{_mandir}/man1/systemd-sysusers.1.gz
%{_mandir}/man5/sysusers.d.5.gz
%{_mandir}/man8/systemd-sysusers.service.8.gz
%endif
%{system_unit_dir}/systemd-sysusers.service
%{system_unit_dir}/sysinit.target.wants/systemd-sysusers.service

%if %{with network}
%files resolved
%{_bindir}/systemd-resolve
%{_bindir}/resolvectl
%{_bindir}/resolvconf
%config(noreplace) %{_sysconfdir}/systemd/resolved.conf
%{tmpfiles_dir}/systemd-resolve.conf
%{sysusers_dir}/systemd-resolve.conf
%{bash_completions_dir}/systemd-resolve
%if %{with docs}
%{_mandir}/man1/resolvectl.1.gz
%{_mandir}/man5/resolved.conf.5.gz
%{_mandir}/man5/resolved.conf.d.5.gz
%{_mandir}/man8/libnss_resolve.so.2.8.gz
%{_mandir}/man8/nss-resolve.8.gz
%{_mandir}/man8/systemd-resolved.8.gz
%{_mandir}/man8/systemd-resolved.service.8.gz
%endif
%dir %{_datadir}/dbus-1/interfaces
%{_datadir}/dbus-1/interfaces/org.freedesktop.resolve1.Manager.xml
%{_datadir}/dbus-1/interfaces/org.freedesktop.resolve1.Link.xml
%dir %{_datadir}/dbus-1/system-services
%{_datadir}/dbus-1/system-services/org.freedesktop.resolve1.service
%dir %{_datadir}/dbus-1/system.d
%{_datadir}/dbus-1/system.d/org.freedesktop.resolve1.conf
%dir %{_datadir}/polkit-1/actions
%{_datadir}/polkit-1/actions/org.freedesktop.resolve1.policy
%{bash_completions_dir}/resolvectl
%dir %{zsh_completions_dir}
%{zsh_completions_dir}/_resolvectl
%{_libdir}/libnss_resolve.so.2
%dir %{pkgdir}
%{pkgdir}/systemd-resolved
%dir %{pkgdir}/system
%{system_unit_dir}/systemd-resolved.service
%{system_unit_dir}/systemd-resolved-monitor.socket
%{system_unit_dir}/systemd-resolved-varlink.socket
%ghost /etc/resolv.conf
%endif

%files devel
%{_includedir}/systemd/
%{_includedir}/libudev.h
%{_libdir}/libsystemd.so
%{_libdir}/libudev.so
%{_libdir}/pkgconfig/libsystemd.pc
%{_libdir}/pkgconfig/libudev.pc
%{_datadir}/dbus-1/interfaces/*.xml
%{_datadir}/pkgconfig/systemd.pc
%{_datadir}/pkgconfig/udev.pc

%files udev
%{_libdir}/libudev.so*
%{pkgdir}/network/99-default.link
%{_bindir}/systemd-hwdb
%{_bindir}/udevadm
%dir %{pkgdir}
%{pkgdir}/systemd-udevd
%config(noreplace) %{_sysconfdir}/systemd/coredump.conf
%config(noreplace) %{_sysconfdir}/systemd/pstore.conf
%config(noreplace) %{_sysconfdir}/systemd/sleep.conf
%{_localstatedir}/lib/systemd/random-seed
%if %{with docs}
%{_mandir}/man8/udevadm.8.gz
%{_mandir}/man7/udev.7.gz
%{_mandir}/man5/udev.conf.5.gz
%{_mandir}/man5/hwdb.7.gz
%{_mandir}/man5/systemd.dnssd.5.gz
%{_mandir}/man5/systemd.link.5.gz
%{_mandir}/man5/systemd.netdev.5.gz
%{_mandir}/man5/systemd.network.5.gz
%{_mandir}/man8/systemd-hwdb.8.gz
%endif
%{_sysconfdir}/udev
%ghost %{_sysconfdir}/udev/hwdb.bin
%config(noreplace) %{_sysconfdir}/udev/udev.conf
%config(noreplace) %{_sysconfdir}/udev/iocost.conf
%{_prefix}/lib/udev/ata_id
%{_prefix}/lib/udev/cdrom_id
%{_prefix}/lib/udev/dmi_memory_id
%{_prefix}/lib/udev/fido_id
%{_prefix}/lib/udev/iocost
%{_prefix}/lib/udev/iocost.conf
%{_prefix}/lib/udev/mtd_probe
%{_prefix}/lib/udev/scsi_id
%{_prefix}/lib/udev/udev.conf
%{_prefix}/lib/udev/v4l_id
%{_prefix}/lib/udev/hwdb.d/*
%{_prefix}/lib/udev/rules.d/*
%{bash_completions_dir}/udevadm
%{bash_completions_dir}/timedatectl
%{bash_completions_dir}/systemd-hwdb
%{zsh_completions_dir}/_systemd-hwdb
%{_prefix}/lib/modprobe.d/systemd.conf
%{zsh_completions_dir}/_udevadm

%{_datadir}/factory/etc/vconsole.conf
%{system_unit_dir}/initrd-udevadm-cleanup-db.service
%{system_unit_dir}/systemd-hwdb-update.service
%{system_unit_dir}/systemd-udev-load-credentials.service
%{system_unit_dir}/systemd-udev-settle.service
%{system_unit_dir}/systemd-udev-trigger.service
%{system_unit_dir}/systemd-udevd-control.socket
%{system_unit_dir}/systemd-udevd-kernel.socket
%{system_unit_dir}/systemd-udevd-varlink.socket
%{system_unit_dir}/systemd-udevd.service
%{system_unit_dir}/sockets.target.wants/systemd-udevd-kernel.socket
%{system_unit_dir}/sockets.target.wants/systemd-udevd-varlink.socket
%{system_unit_dir}/sysinit.target.wants/systemd-hwdb-update.service
%{system_unit_dir}/sysinit.target.wants/systemd-udev-trigger.service
%{system_unit_dir}/sysinit.target.wants/systemd-udevd.service

%files timesyncd
%dir %{pkgdir}
%{system_unit_dir}/dbus-org.freedesktop.timedate1.service
%{pkgdir}/systemd-time-wait-sync
%{pkgdir}/systemd-timedated
%{pkgdir}/systemd-timesyncd
%{system_unit_dir}/systemd-time-wait-sync.service
%{system_unit_dir}/systemd-timedated.service
%{system_unit_dir}/systemd-timesyncd.service
%{pkgdir}/ntp-units.d/80-systemd-timesync.list
%{pkgdir}/timesyncd.conf
%{sysusers_dir}/systemd-timesync.conf
%config(noreplace) %{_sysconfdir}/systemd/timesyncd.conf
%{_localstatedir}/lib/systemd/timesync/clock
%{_datadir}/dbus-1/system-services/org.freedesktop.timesync1.service
%{_datadir}/dbus-1/system-services/org.freedesktop.timedate1.service
%{_datadir}/dbus-1/system.d/org.freedesktop.timesync1.conf
%{_datadir}/dbus-1/system.d/org.freedesktop.timedate1.conf
%{_datadir}/polkit-1/actions/org.freedesktop.timedate1.policy
%{_datadir}/polkit-1/actions/org.freedesktop.timesync1.policy

%if %{with ukify}
%files ukify
%{_bindir}/ukify
%{_prefix}/lib/kernel/install.d/60-ukify.install
%{_prefix}/lib/kernel/uki.conf
%dir %{pkgdir}
%{pkgdir}/ukify
%if %{with docs}
%{_mandir}/man1/ukify.1.gz
%endif
%endif

%files boot
%{pkgdir}/boot/efi/systemd-boot*.efi
# %%{pkgdir}/boot/efi/systemd-stub*.efi
%{pkgdir}/boot/efi/*.efi.stub
%dir %{pkgdir}/boot/hwids
%{pkgdir}/boot/hwids/*
%if %{with docs}
%{_mandir}/man8/bootctl.8.gz
%{_mandir}/man7/systemd-boot.7.gz
%{_mandir}/man5/loader.conf.5.gz
%endif
%{_bindir}/bootctl
%{bash_completions_dir}/bootctl
%{zsh_completions_dir}/_bootctl
%{system_unit_dir}/systemd-bootctl.socket
%{system_unit_dir}/systemd-bootctl@.service
%{system_unit_dir}/systemd-boot-clear-sysfail.service
%{system_unit_dir}/systemd-boot-random-seed.service
%{system_unit_dir}/systemd-boot-update.service
%{system_unit_dir}/sockets.target.wants/systemd-bootctl.socket
%{system_unit_dir}/sysinit.target.wants/systemd-boot-random-seed.service
%{system_unit_dir}/systemd-sysupdate-notify-bootctl.socket
%{system_unit_dir}/systemd-sysupdate-notify-bootctl@.service

%files container
%ghost %dir %attr(0700,-,-) /var/lib/machines
%{_bindir}/machinectl
%{_bindir}/portablectl
%{_bindir}/systemd-nspawn
%{tmpfiles_dir}/systemd-nspawn.conf
%{pkgdir}/portable/profile/default/service.conf
%{pkgdir}/portable/profile/nonetwork/service.conf
%{pkgdir}/portable/profile/strict/service.conf
%{pkgdir}/portable/profile/trusted/service.conf
%dir %{pkgdir}/oci-registry
%{pkgdir}/oci-registry/default.oci-registry
%{pkgdir}/oci-registry/image.alpine.oci-registry
%{pkgdir}/oci-registry/image.archlinux.oci-registry
%{pkgdir}/oci-registry/image.debian.oci-registry
%{pkgdir}/oci-registry/image.fedora-minimal.oci-registry
%{pkgdir}/oci-registry/image.fedora.oci-registry
%{pkgdir}/oci-registry/image.ubuntu.oci-registry
%{pkgdir}/oci-registry/registry.docker.io.oci-registry
%{pkgdir}/oci-registry/registry.fedora.oci-registry

%{bash_completions_dir}/systemd-nspawn
%if %{without bootstrap}
%{_bindir}/importctl
%{_bindir}/systemd-vmspawn
%{bash_completions_dir}/importctl
%{bash_completions_dir}/systemd-vmspawn
%{_datadir}/dbus-1/services/org.freedesktop.import1.service
%{_datadir}/dbus-1/services/org.freedesktop.machine1.service
%{_datadir}/dbus-1/system-services/org.freedesktop.import1.service
%{_datadir}/dbus-1/system.d/org.freedesktop.import1.conf
%{_datadir}/polkit-1/actions/org.freedesktop.import1.policy
%endif
%if %{with docs}
%{_mandir}/man1/machinectl.1.gz
%{_mandir}/man1/portablectl.1.gz
%{_mandir}/man1/systemd-nspawn.1.gz
%{_mandir}/man5/nspawn.5.gz
%{_mandir}/man5/portabled.conf.5.gz
%{_mandir}/man5/portabled.conf.d.5.gz
%{_mandir}/man8/systemd-machined.service.8.gz
%{_mandir}/man8/systemd-portabled.service.8.gz
%endif
%dir %{_datadir}/dbus-1/interfaces
%{_datadir}/dbus-1/interfaces/org.freedesktop.machine1.Manager.xml
%{_datadir}/dbus-1/interfaces/org.freedesktop.portable1.Manager.xml
%dir %{_datadir}/dbus-1/system-services
%{_datadir}/dbus-1/system-services/org.freedesktop.machine1.service
%{_datadir}/dbus-1/system-services/org.freedesktop.portable1.service
%dir %{_datadir}/dbus-1/system.d
%{_datadir}/dbus-1/system.d/org.freedesktop.machine1.conf
%{_datadir}/dbus-1/system.d/org.freedesktop.portable1.conf
%{_datadir}/dbus-1/services/org.freedesktop.portable1.service
%dir %{_datadir}/polkit-1/actions
%{_datadir}/polkit-1/actions/org.freedesktop.machine1.policy
%{_datadir}/polkit-1/actions/org.freedesktop.portable1.policy
%{bash_completions_dir}/machinectl
%dir %{zsh_completions_dir}
%{zsh_completions_dir}/_machinectl
%{zsh_completions_dir}/_systemd-nspawn
%{pkgdir}/systemd-machined
%{pkgdir}/systemd-portabled
%if %{without bootstrap}
%{pkgdir}/system-generators/systemd-import-generator
%{pkgdir}/systemd-export
%{pkgdir}/systemd-import
%{pkgdir}/systemd-import-fs
%{pkgdir}/systemd-importd
%{pkgdir}/systemd-pull
%{system_unit_dir}/dbus-org.freedesktop.import1.service
%{system_unit_dir}/systemd-importd.service
%{system_unit_dir}/systemd-importd.socket
%{system_unit_dir}/sockets.target.wants/systemd-importd.socket
%{system_unit_dir}/systemd-vmspawn@.service
%{user_unit_dir}/dbus-org.freedesktop.import1.service
%{user_unit_dir}/systemd-importd.service
%{user_unit_dir}/systemd-importd.socket
%{user_unit_dir}/sockets.target.wants/systemd-importd.socket
%{user_unit_dir}/systemd-vmspawn@.service
%endif
%{system_unit_dir}/machines.target
%{system_unit_dir}/dbus-org.freedesktop.machine1.service
%{system_unit_dir}/dbus-org.freedesktop.portable1.service
%{system_unit_dir}/systemd-machined.service
%{system_unit_dir}/systemd-machined.socket
%{system_unit_dir}/sockets.target.wants/systemd-machined.socket
%{system_unit_dir}/systemd-portabled.service
%{system_unit_dir}/systemd-nspawn@.service
%{user_unit_dir}/machines.target
%{user_unit_dir}/dbus-org.freedesktop.machine1.service
%{user_unit_dir}/dbus-org.freedesktop.portable1.service
%{user_unit_dir}/portable/profile/default/service.conf
%{user_unit_dir}/portable/profile/nonetwork/service.conf
%{user_unit_dir}/portable/profile/strict/service.conf
%{user_unit_dir}/portable/profile/trusted/service.conf
%{user_unit_dir}/systemd-machined.service
%{user_unit_dir}/systemd-machined.socket
%{user_unit_dir}/sockets.target.wants/systemd-machined.socket
%{user_unit_dir}/systemd-nspawn@.service
%{user_unit_dir}/systemd-portabled.service

%if %{with journal_remote}
%files journal-remote
%dir %{pkgdir}
%{pkgdir}/systemd-journal-gatewayd
%{pkgdir}/systemd-journal-remote
%{pkgdir}/systemd-journal-upload
%{system_unit_dir}/systemd-journal-gatewayd.service
%{system_unit_dir}/systemd-journal-gatewayd.socket
%{system_unit_dir}/systemd-journal-remote.service
%{system_unit_dir}/systemd-journal-remote.socket
%{system_unit_dir}/systemd-journal-upload.service
%{pkgdir}/journal-remote.conf
%config(noreplace) %{_sysconfdir}/systemd/journal-remote.conf
%config(noreplace) %{_sysconfdir}/systemd/journal-upload.conf
%{sysusers_dir}/systemd-remote.conf
%if %{with docs}
%{_mandir}/man8/systemd-journal-gatewayd.8.gz
%{_mandir}/man8/systemd-journal-gatewayd.service.8.gz
%{_mandir}/man8/systemd-journal-gatewayd.socket.8.gz
%{_mandir}/man8/systemd-journal-remote.8.gz
%{_mandir}/man8/systemd-journal-remote.service.8.gz
%{_mandir}/man8/systemd-journal-remote.socket.8.gz
%{_mandir}/man8/systemd-journal-upload.8.gz
%{_mandir}/man8/systemd-journal-upload.service.8.gz
%{_mandir}/man5/journal-remote.conf.5.gz
%{_mandir}/man5/journal-remote.conf.d.5.gz
%{_mandir}/man5/journal-upload.conf.5.gz
%{_mandir}/man5/journal-upload.conf.d.5.gz
%endif
%{_sharedstatedir}/systemd/journal-upload
%ghost %{_localstatedir}/lib/systemd/journal-upload/state
%{_localstatedir}/lib/private/systemd/journal-upload/state
%{_datadir}/systemd/gatewayd/browse.html
%endif

%if %{with network}
%files networkd
%{_bindir}/networkctl
%config(noreplace) %{_sysconfdir}/systemd/networkd.conf
%{tmpfiles_dir}/systemd-network.conf
%{sysusers_dir}/systemd-network.conf
%{pkgdir}/network/80-6rd-tunnel.link
%{pkgdir}/network/80-6rd-tunnel.network
%{pkgdir}/network/80-auto-link-local.network.example
%{pkgdir}/network/80-container-host0-tun.network
%{pkgdir}/network/80-container-host0.network
%{pkgdir}/network/80-container-vb.link
%{pkgdir}/network/80-container-vb.network
%{pkgdir}/network/80-container-ve.link
%{pkgdir}/network/80-container-ve.network
%{pkgdir}/network/80-container-vz.link
%{pkgdir}/network/80-container-vz.network
%{pkgdir}/network/80-namespace-ns-tun.link
%{pkgdir}/network/80-namespace-ns-tun.network
%{pkgdir}/network/80-namespace-ns.link
%{pkgdir}/network/80-namespace-ns.network
%{pkgdir}/network/80-vm-vt.link
%{pkgdir}/network/80-vm-vt.network
%{pkgdir}/network/80-wifi-adhoc.network
%{pkgdir}/network/80-wifi-ap.network.example
%{pkgdir}/network/80-wifi-station.network.example
%{pkgdir}/network/89-ethernet.network.example
%{pkgdir}/networkd.conf
%if %{with docs}
%{_mandir}/man1/networkctl.1.gz
%{_mandir}/man5/networkd.conf.5.gz
%{_mandir}/man5/networkd.conf.d.5.gz
%{_mandir}/man8/systemd-networkd.8.gz
%{_mandir}/man8/systemd-networkd.service.8.gz
%{_mandir}/man8/systemd-networkd-wait-online.8.gz
%{_mandir}/man8/systemd-networkd-wait-online.service.8.gz
%endif
%dir %{_datadir}/dbus-1/interfaces
%{_datadir}/dbus-1/interfaces/org.freedesktop.network1.Manager.xml
%{_datadir}/dbus-1/interfaces/org.freedesktop.network1.Link.xml
%{_datadir}/dbus-1/interfaces/org.freedesktop.network1.Network.xml
%{_datadir}/dbus-1/interfaces/org.freedesktop.network1.DHCPServer.xml
%{_datadir}/dbus-1/interfaces/org.freedesktop.network1.DHCPv6Client.xml
%dir %{_datadir}/dbus-1/system-services
%{_datadir}/dbus-1/system-services/org.freedesktop.network1.service
%dir %{_datadir}/dbus-1/system.d
%{_datadir}/dbus-1/system.d/org.freedesktop.network1.conf
%dir %{_datadir}/polkit-1/actions
%{_datadir}/polkit-1/actions/org.freedesktop.network1.policy
%if %{without bootstrap}
%{_datadir}/polkit-1/rules.d/systemd-networkd.rules
%endif
%{bash_completions_dir}/networkctl
%dir %{zsh_completions_dir}
%{zsh_completions_dir}/_networkctl
%{pkgdir}/systemd-network-generator
%{pkgdir}/systemd-networkd
%{pkgdir}/systemd-networkd-wait-online
%{system_unit_dir}/systemd-networkd.service
%{system_unit_dir}/systemd-networkd.socket
%{system_unit_dir}/systemd-network-generator.service
%{system_unit_dir}/systemd-networkd-resolve-hook.socket
%{system_unit_dir}/systemd-networkd-wait-online.service

%files networkd-defaults
%{pkgdir}/network/80-auto-link-local.network
%{pkgdir}/network/80-wifi-ap.network
%{pkgdir}/network/80-wifi-station.network
%{pkgdir}/network/89-ethernet.network
%endif

%files oomd-defaults
%config(noreplace) %{_sysconfdir}/systemd/oomd.conf

%if %{without bootstrap}
%files cryptsetup
%{_bindir}/systemd-cryptenroll
%{_bindir}/systemd-cryptsetup
%{pkgdir}/systemd-cryptsetup
%{bash_completions_dir}/systemd-cryptenroll
%{zsh_completions_dir}/_systemd-cryptenroll
%{_datadir}/polkit-1/actions/io.systemd.cryptenroll.policy
%{_libdir}/cryptsetup/libcryptsetup-token-systemd-pkcs11.so
%{system_unit_dir}/systemd-cryptenroll-firstboot.service
%{system_unit_dir}/systemd-cryptenroll.socket
%{system_unit_dir}/systemd-cryptenroll@.service
%{system_unit_dir}/initrd.target.wants/systemd-cryptenroll-firstboot.service
%{system_unit_dir}/sockets.target.wants/systemd-cryptenroll.socket

%files homed
%{_bindir}/homectl
%{_bindir}/systemd-home-fallback-shell
%{pkgdir}/homed.conf
%{pkgdir}/systemd-homed
%{pkgdir}/systemd-homework
%config(noreplace) %{_sysconfdir}/systemd/homed.conf
%{bash_completions_dir}/homectl
%dir %{_datadir}/dbus-1/system-services
%{_datadir}/dbus-1/system-services/org.freedesktop.home1.service
%dir %{_datadir}/dbus-1/system.d
%{_datadir}/dbus-1/system.d/org.freedesktop.home1.conf
%dir %{_datadir}/polkit-1/actions
%{_datadir}/polkit-1/actions/org.freedesktop.home1.policy
%{system_unit_dir}/systemd-homed*
%endif

%changelog
%autochangelog
