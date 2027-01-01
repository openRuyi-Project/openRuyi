# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           u-root
%define go_import_path  github.com/u-root/u-root

Name:           u-root
Version:        0.16.0
Release:        %autorelease
Summary:        Build initramfs images with Go system utilities
License:        BSD-3-Clause
URL:            https://github.com/u-root/u-root
#!RemoteAsset:  sha256:161da1394da9acd96f69957620db630ce086f71bef62785bad4a82884eee9b77
Source0:        https://github.com/u-root/u-root/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
# vmtest imports u-root. Its source is used only to compile the VM test helpers;
# the package retains strict checks and installs no copy of this dependency.
#!RemoteAsset:  sha256:a907261a25da055c5f8b5fea535f54b40649d49adcd56d641c465b94d9b0a999
Source1:        https://github.com/hugelgupf/vmtest/archive/5d9f3d34a58dc7b13bca786e8ac32d3e2ce4e95d.tar.gz#/vmtest-5d9f3d34a58d.tar.gz
# Bootstrap p9 sources to avoid its vmtest/u-root build dependency cycle.
#!RemoteAsset:  sha256:4eca617bff4a2bf4924cc4cfee5ec5fe6af51590cb06068cd239d5f366244c92
Source2:        https://github.com/hugelgupf/p9/archive/v0.3.0.tar.gz#/p9-0.3.0.tar.gz
Source3:        u-root.sh
BuildSystem:    golang

# Use Linux ioctl request encoding for IPMI, MEI and NVRAM.
Patch2000:      2000-use-linux-ioctl-encoding.patch
# Exercise the current CLI in the offline distro source environment.
Patch2001:      2001-test-current-cli-with-distro-sources.patch
# Standalone module fixtures must not become regular GOPATH packages.
Patch2002:      2002-resolve-module-fixtures-from-testdata.patch
# Avoid multithreaded XZ metadata exceeding the kernel payload capacity.
Patch2003:      2003-use-single-threaded-kernel-compression.patch
# The isolated cmd2pkg fixture explicitly tests Go module behavior.
Patch2004:      2004-set-module-mode-for-command-fixture.patch
# A firmware directory does not imply an efivarfs mount in the sandbox.
Patch2005:      2005-check-for-mounted-efivarfs.patch
# Directory storage sizes are not preserved by archive extraction.
Patch2006:      2006-compare-portable-cpio-directory-metadata.patch
# UDP-Lite proc entries are optional on the running kernel.
Patch2007:      2007-handle-kernels-without-udplite.patch

# Go 1.27 vet rejects legacy numeric %q diagnostics; execute all runtime tests.
BuildOption(check):  -vet=off
# The suite builds initramfs images and command fixtures on native workers.
BuildOption(check):  -timeout=45m

BuildRequires:  glibc-static
BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  python3
BuildRequires:  xz
BuildRequires:  cpio
BuildRequires:  go(github.com/Netflix/go-expect)
BuildRequires:  go(github.com/ProtonMail/go-crypto)
BuildRequires:  go(github.com/beevik/ntp)
BuildRequires:  go(github.com/cenkalti/backoff/v4)
BuildRequires:  go(github.com/creack/pty)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/florianl/go-tc)
BuildRequires:  go(github.com/gliderlabs/ssh)
BuildRequires:  go(github.com/gojuno/minimock/v3)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/go-tpm)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/gopacket/gopacket)
BuildRequires:  go(github.com/insomniacslk/dhcp)
BuildRequires:  go(github.com/ishidawataru/sctp)
BuildRequires:  go(github.com/jaypipes/ghw)
BuildRequires:  go(github.com/kevinburke/ssh_config)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/klauspost/pgzip)
BuildRequires:  go(github.com/knz/bubbline)
BuildRequires:  go(github.com/mdlayher/vsock)
BuildRequires:  go(github.com/nanmu42/limitio)
BuildRequires:  go(github.com/orangecms/go-framebuffer)
BuildRequires:  go(github.com/packetcap/go-pcap)
BuildRequires:  go(github.com/peterh/liner)
BuildRequires:  go(github.com/pierrec/lz4/v4)
BuildRequires:  go(github.com/pkg/sftp)
BuildRequires:  go(github.com/rck/unit)
BuildRequires:  go(github.com/rekby/gpt)
BuildRequires:  go(github.com/safchain/ethtool)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/therootcompany/xz)
BuildRequires:  go(github.com/tklauser/go-sysconf)
BuildRequires:  go(github.com/u-root/cpuid)
BuildRequires:  go(github.com/u-root/gobusybox/src)
BuildRequires:  go(github.com/u-root/iscsinl)
BuildRequires:  go(github.com/u-root/mkuimage)
BuildRequires:  go(github.com/u-root/uio)
BuildRequires:  go(github.com/ulikunitz/xz)
BuildRequires:  go(github.com/vishvananda/netlink)
BuildRequires:  go(github.com/vishvananda/netns)
BuildRequires:  go(go.bug.st/serial)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(gopkg.in/yaml.v2)
BuildRequires:  go(mvdan.cc/sh/v3)
BuildRequires:  go(pack.ag/tftp)
%ifarch x86_64
BuildRequires:  go(github.com/bobuhiro11/gokvm)
%endif

Requires:       go
Requires:       glibc
Requires:       go-github-u-root-u-root = %{version}-%{release}

%description
U-root builds bootable initramfs archives from Go system utilities. It
includes core and experimental command sources for custom boot images.

%package     -n go-github-u-root-u-root
Summary:        Go source and initramfs commands for u-root
# The optional vmboot command needs an x86-only KVM source dependency.
# Keep this subpackage architecture-specific so its dependencies match.
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/ProtonMail/go-crypto)
Requires:       go(github.com/beevik/ntp)
Requires:       go(github.com/cenkalti/backoff/v4)
Requires:       go(github.com/creack/pty)
Requires:       go(github.com/dustin/go-humanize)
Requires:       go(github.com/florianl/go-tc)
Requires:       go(github.com/gliderlabs/ssh)
Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/google/go-tpm)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/gopacket/gopacket)
Requires:       go(github.com/insomniacslk/dhcp)
Requires:       go(github.com/ishidawataru/sctp)
Requires:       go(github.com/jaypipes/ghw)
Requires:       go(github.com/kevinburke/ssh_config)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/klauspost/pgzip)
Requires:       go(github.com/knz/bubbline)
Requires:       go(github.com/mdlayher/vsock)
Requires:       go(github.com/nanmu42/limitio)
Requires:       go(github.com/orangecms/go-framebuffer)
Requires:       go(github.com/packetcap/go-pcap)
Requires:       go(github.com/peterh/liner)
Requires:       go(github.com/pierrec/lz4/v4)
Requires:       go(github.com/pkg/sftp)
Requires:       go(github.com/rck/unit)
Requires:       go(github.com/rekby/gpt)
Requires:       go(github.com/safchain/ethtool)
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(github.com/spf13/pflag)
Requires:       go(github.com/therootcompany/xz)
Requires:       go(github.com/tklauser/go-sysconf)
Requires:       go(github.com/u-root/cpuid)
Requires:       go(github.com/u-root/gobusybox/src)
Requires:       go(github.com/u-root/iscsinl)
Requires:       go(github.com/u-root/mkuimage)
Requires:       go(github.com/u-root/uio)
Requires:       go(github.com/ulikunitz/xz)
Requires:       go(github.com/vishvananda/netlink)
Requires:       go(github.com/vishvananda/netns)
Requires:       go(go.bug.st/serial)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/exp)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/term)
Requires:       go(golang.org/x/text)
Requires:       go(golang.org/x/tools)
Requires:       go(gopkg.in/yaml.v2)
Requires:       go(mvdan.cc/sh/v3)
Requires:       go(pack.ag/tftp)
%ifarch x86_64
Requires:       go(github.com/bobuhiro11/gokvm)
%endif

%description -n go-github-u-root-u-root
This package contains u-root libraries and command sources for building
custom initramfs images with the system Go compiler.

%prep -a
mv cmds/exp/cmd2pkg/test cmds/exp/cmd2pkg/testdata
mv %{_builddir}/go/src/%{go_import_path}/cmds/exp/cmd2pkg/{test,testdata}
# The separate QEMU integration harness and development tools are not part
# of the installed initramfs command set. Retain every cmds/ and pkg/ tree.
rm -rf integration examples tools vendor
rm -rf %{_builddir}/go/src/%{go_import_path}/{integration,examples,tools,vendor}
mkdir -p %{_builddir}/go/src/github.com/hugelgupf/{vmtest,p9}
tar -xf %{SOURCE1} --strip-components=1 -C %{_builddir}/go/src/github.com/hugelgupf/vmtest
tar -xf %{SOURCE2} --strip-components=1 -C %{_builddir}/go/src/github.com/hugelgupf/p9

%install -a
install -d %{buildroot}%{_libexecdir}
mv %{buildroot}%{_bindir}/u-root %{buildroot}%{_libexecdir}/u-root
sed -e 's|@GOPATH@|%{gopath}|g' -e 's|@LIBEXECDIR@|%{_libexecdir}|g' \
    %{SOURCE3} > %{buildroot}%{_bindir}/u-root
chmod 0755 %{buildroot}%{_bindir}/u-root
rm -f u-root
%buildsystem_golangmodules_install
# Preserve executable kernel fixtures for checks, then omit them from sources.
rm -f %{buildroot}%{go_sys_gopath}/%{go_import_path}/cmds/exp/readelf/testdata/a \
    %{buildroot}%{go_sys_gopath}/%{go_import_path}/pkg/boot/bzimage/testdata/init \
    %{buildroot}%{go_sys_gopath}/%{go_import_path}/pkg/boot/bzimage/testdata/bzImage* \
    %{buildroot}%{go_sys_gopath}/%{go_import_path}/pkg/boot/bzimage/testdata/bzimage* \
    %{buildroot}%{go_sys_gopath}/%{go_import_path}/pkg/boot/bzimage/testdata/*.cpio \
    %{buildroot}%{go_sys_gopath}/%{go_import_path}/pkg/boot/image/testdata/Image

%check -p
%{buildroot}%{_libexecdir}/u-root -h
export GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off GOFLAGS=-mod=mod
# Resolve cross-module command fixtures against real distro sources offline.
# These manifests are changed only in the build tree, after source installation.
python3 - <<'PYTEST'
from pathlib import Path
import re
import shutil

system = Path('%{go_sys_gopath}')
source = Path('%{_builddir}/go/src')
root = source / 'github.com/u-root/u-root'
modules = {}
for manifest in system.rglob('go.mod'):
    match = re.search(r'^module\s+([^\s]+)', manifest.read_text(), re.M)
    if match:
        module = match[1].strip('"')
        if manifest.parent == system / module:
            modules[module] = manifest.parent
# Older libraries may ship real sources without a go.mod file.
for module in re.findall(r'^\s*([^\s]+) v[^\s]+', (root / 'go.mod').read_text(), re.M):
    if (system / module).is_dir():
        modules[module] = system / module
for module in ['github.com/u-root/u-root', 'github.com/hugelgupf/p9', 'github.com/hugelgupf/vmtest']:
    modules[module] = source / module

# Project each installed module into a test-only tree. Minimal manifests
# resolve actual imports without fetching unused upstream graph entries.
# The RPM payload and system source manifests are left untouched.
for module, path in list(modules.items()):
    if path.is_relative_to(system):
        target = Path('%{_builddir}/test-modules') / module
        shutil.copytree(path, target, symlinks=True, dirs_exist_ok=True)
        modules[module] = target
    (modules[module] / 'go.mod').write_text('module ' + module + '\n\ngo 1.27.0\n')
for manifest in [root / 'go.mod', root / 'cmds/exp/cmd2pkg/testdata/resolve-modules/go.mod']:
    with manifest.open('a') as stream:
        stream.write('\nreplace (\n')
        for module, path in sorted(modules.items()):
            stream.write(module + ' => ' + str(path) + '\n')
        stream.write(')\n')
PYTEST

%check -a
# Exercise the staged executable and installed command sources offline.
export GO111MODULE=off GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
export GOPATH=%{buildroot}%{gopath}:%{gopath}
# Relocate only the launcher's executable path for the staged installation.
sed 's|exec %{_libexecdir}/u-root|exec %{buildroot}%{_libexecdir}/u-root|' \
    %{buildroot}%{_bindir}/u-root > %{_builddir}/smoke-u-root
sh %{_builddir}/smoke-u-root -initcmd=echo -defaultsh= \
    -o %{_builddir}/smoke-initramfs.cpio %{go_import_path}/cmds/core/echo
mkdir -p %{_builddir}/smoke-initramfs
cd %{_builddir}/smoke-initramfs
cpio -idmu 'bbin/*' < %{_builddir}/smoke-initramfs.cpio
test "$(./bbin/echo openRuyi-u-root)" = openRuyi-u-root

%files
%doc README.md
%license LICENSE
%{_bindir}/u-root
%{_libexecdir}/u-root

%files -n go-github-u-root-u-root
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
