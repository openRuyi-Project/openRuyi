# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           moby-sys
%define go_import_path  github.com/moby/sys
%global go2spec_combine 1

%define ver_atomicwriter  0.1.0
%define ver_capability    0.4.0
%define ver_mount         0.3.5
%define ver_mountinfo     0.7.2
%define ver_reexec        0.1.0
%define ver_sequential    0.7.0
%define ver_signal        0.7.0
%define ver_symlink       0.3.0
%define ver_user          0.4.1
%define ver_userns        0.1.0

%global go_submodules %{expand:
github.com/moby/sys/atomicwriter %{ver_atomicwriter}
github.com/moby/sys/capability %{ver_capability}
github.com/moby/sys/mount %{ver_mount}
github.com/moby/sys/mountinfo %{ver_mountinfo}
github.com/moby/sys/reexec %{ver_reexec}
github.com/moby/sys/sequential %{ver_sequential}
github.com/moby/sys/signal %{ver_signal}
github.com/moby/sys/symlink %{ver_symlink}
github.com/moby/sys/user %{ver_user}
github.com/moby/sys/userns %{ver_userns}
}

# Upstream mountinfo tests trip Go vet on non-constant format strings.
%global go_test_flags_default -v -vet=off

Name:           go-github-moby-sys
Version:        20260605
Release:        %autorelease
Summary:        Go system utility modules from Moby
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause
URL:            https://github.com/moby/sys
# Module: github.com/moby/sys/atomicwriter@v0.1.0
#!RemoteAsset:  sha256:a43a7148f3866be0752c515f32bd9ca1c96a4cc336b7e61af31932ee434da873
Source0:        https://proxy.golang.org/github.com/moby/sys/atomicwriter/@v/v%{ver_atomicwriter}.zip#/module-0-v%{ver_atomicwriter}.zip
# Module: github.com/moby/sys/capability@v0.4.0
#!RemoteAsset:  sha256:3502bba106a402fd440d1d4e8eb5ca741da4d70a674e8313725838ec8e22b44c
Source1:        https://proxy.golang.org/github.com/moby/sys/capability/@v/v%{ver_capability}.zip#/module-1-v%{ver_capability}.zip
# Module: github.com/moby/sys/mount@v0.3.5
#!RemoteAsset:  sha256:44fd91b502ef898dbd0bff014badde81e2496f95d32ab0c55f63a6f05192ef95
Source2:        https://proxy.golang.org/github.com/moby/sys/mount/@v/v%{ver_mount}.zip#/module-2-v%{ver_mount}.zip
# Module: github.com/moby/sys/mountinfo@v0.7.2
#!RemoteAsset:  sha256:94f79687bc3b72ca4cc60fafda851454fefc0ef04bdb4499e8c7c2b2e231b5d3
Source3:        https://proxy.golang.org/github.com/moby/sys/mountinfo/@v/v%{ver_mountinfo}.zip#/module-3-v%{ver_mountinfo}.zip
# Module: github.com/moby/sys/reexec@v0.1.0
#!RemoteAsset:  sha256:3d9e1e4628e61f0e86aab5a0f4f947396686e12102721590bd0966f3600bae22
Source4:        https://proxy.golang.org/github.com/moby/sys/reexec/@v/v%{ver_reexec}.zip#/module-4-v%{ver_reexec}.zip
# Module: github.com/moby/sys/sequential@v0.7.0
#!RemoteAsset:  sha256:7079b80c6b1ce943a924f1b6daa9fc05ba8ce1c6e37da354dca5aada6510291b
Source5:        https://proxy.golang.org/github.com/moby/sys/sequential/@v/v%{ver_sequential}.zip#/module-5-v%{ver_sequential}.zip
# Module: github.com/moby/sys/signal@v0.7.0
#!RemoteAsset:  sha256:a4cf779b1b9bc3e1232c9c66a98d518a33d65f7b2cdf2c327476963993b915ae
Source6:        https://proxy.golang.org/github.com/moby/sys/signal/@v/v%{ver_signal}.zip#/module-6-v%{ver_signal}.zip
# Module: github.com/moby/sys/symlink@v0.3.0
#!RemoteAsset:  sha256:c0036c97c9b7b7a246468165a968fedd974691161b083f1e7e99bafc58e57451
Source7:        https://proxy.golang.org/github.com/moby/sys/symlink/@v/v%{ver_symlink}.zip#/module-7-v%{ver_symlink}.zip
# Module: github.com/moby/sys/user@v0.4.1
#!RemoteAsset:  sha256:acfdb68bda18ee112adacf55e0b20752a1f5633c55fb020f2a10a9b2eeaec46a
Source8:        https://proxy.golang.org/github.com/moby/sys/user/@v/v%{ver_user}.zip#/module-8-v%{ver_user}.zip
# Module: github.com/moby/sys/userns@v0.1.0
#!RemoteAsset:  sha256:24c102bcc418dedc378fbcaa53b10251b35042f2e86bf088f773250064fe3080
Source9:        https://proxy.golang.org/github.com/moby/sys/userns/@v/v%{ver_userns}.zip#/module-9-v%{ver_userns}.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(golang.org/x/sys/unix)
Requires:       go(golang.org/x/sys/unix)

Provides:       go(github.com/moby/sys) = %{version}
Provides:       go(github.com/moby/sys/atomicwriter) = %{ver_atomicwriter}
Provides:       go(github.com/moby/sys/capability) = %{ver_capability}
Provides:       go(github.com/moby/sys/mount) = %{ver_mount}
Provides:       go(github.com/moby/sys/mountinfo) = %{ver_mountinfo}
Provides:       go(github.com/moby/sys/reexec) = %{ver_reexec}
Provides:       go(github.com/moby/sys/sequential) = %{ver_sequential}
Provides:       go(github.com/moby/sys/signal) = %{ver_signal}
Provides:       go(github.com/moby/sys/symlink) = %{ver_symlink}
Provides:       go(github.com/moby/sys/user) = %{ver_user}
Provides:       go(github.com/moby/sys/userns) = %{ver_userns}

%description
This package bundles the independently tagged atomicwriter, sequential,
mount, mountinfo, reexec, signal, user, and userns modules from
github.com/moby/sys.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/moby/sys/atomicwriter"
cp -a "module-0/github.com/moby/sys/atomicwriter@v%{ver_atomicwriter}/." "gopath/src/github.com/moby/sys/atomicwriter/"
install -D -p -m 0644 "module-0/github.com/moby/sys/atomicwriter@v%{ver_atomicwriter}/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/moby/sys/capability"
cp -a "module-1/github.com/moby/sys/capability@v%{ver_capability}/." "gopath/src/github.com/moby/sys/capability/"
install -D -p -m 0644 "module-1/github.com/moby/sys/capability@v%{ver_capability}/LICENSE" "licenses/module-1/LICENSE"

unzip -q "%{SOURCE2}" -d module-2
mkdir -p "gopath/src/github.com/moby/sys/mount"
cp -a "module-2/github.com/moby/sys/mount@v%{ver_mount}/." "gopath/src/github.com/moby/sys/mount/"
install -D -p -m 0644 "module-2/github.com/moby/sys/mount@v%{ver_mount}/LICENSE" "licenses/module-2/LICENSE"

unzip -q "%{SOURCE3}" -d module-3
mkdir -p "gopath/src/github.com/moby/sys/mountinfo"
cp -a "module-3/github.com/moby/sys/mountinfo@v%{ver_mountinfo}/." "gopath/src/github.com/moby/sys/mountinfo/"
install -D -p -m 0644 "module-3/github.com/moby/sys/mountinfo@v%{ver_mountinfo}/LICENSE" "licenses/module-3/LICENSE"

unzip -q "%{SOURCE4}" -d module-4
mkdir -p "gopath/src/github.com/moby/sys/reexec"
cp -a "module-4/github.com/moby/sys/reexec@v%{ver_reexec}/." "gopath/src/github.com/moby/sys/reexec/"
install -D -p -m 0644 "module-4/github.com/moby/sys/reexec@v%{ver_reexec}/LICENSE" "licenses/module-4/LICENSE"

unzip -q "%{SOURCE5}" -d module-5
mkdir -p "gopath/src/github.com/moby/sys/sequential"
cp -a "module-5/github.com/moby/sys/sequential@v%{ver_sequential}/." "gopath/src/github.com/moby/sys/sequential/"
install -D -p -m 0644 "module-5/github.com/moby/sys/sequential@v%{ver_sequential}/LICENSE" "licenses/module-5/LICENSE"

unzip -q "%{SOURCE6}" -d module-6
mkdir -p "gopath/src/github.com/moby/sys/signal"
cp -a "module-6/github.com/moby/sys/signal@v%{ver_signal}/." "gopath/src/github.com/moby/sys/signal/"
install -D -p -m 0644 "module-6/github.com/moby/sys/signal@v%{ver_signal}/LICENSE" "licenses/module-6/LICENSE"

unzip -q "%{SOURCE7}" -d module-7
mkdir -p "gopath/src/github.com/moby/sys/symlink"
cp -a "module-7/github.com/moby/sys/symlink@v%{ver_symlink}/." "gopath/src/github.com/moby/sys/symlink/"
install -D -p -m 0644 "module-7/github.com/moby/sys/symlink@v%{ver_symlink}/LICENSE" "licenses/module-7/LICENSE"
install -D -p -m 0644 "module-7/github.com/moby/sys/symlink@v%{ver_symlink}/LICENSE.APACHE" "licenses/module-7/LICENSE.APACHE"
install -D -p -m 0644 "module-7/github.com/moby/sys/symlink@v%{ver_symlink}/LICENSE.BSD" "licenses/module-7/LICENSE.BSD"

unzip -q "%{SOURCE8}" -d module-8
mkdir -p "gopath/src/github.com/moby/sys/user"
cp -a "module-8/github.com/moby/sys/user@v%{ver_user}/." "gopath/src/github.com/moby/sys/user/"
install -D -p -m 0644 "module-8/github.com/moby/sys/user@v%{ver_user}/LICENSE" "licenses/module-8/LICENSE"

unzip -q "%{SOURCE9}" -d module-9
mkdir -p "gopath/src/github.com/moby/sys/userns"
cp -a "module-9/github.com/moby/sys/userns@v%{ver_userns}/." "gopath/src/github.com/moby/sys/userns/"
install -D -p -m 0644 "module-9/github.com/moby/sys/userns@v%{ver_userns}/LICENSE" "licenses/module-9/LICENSE"

%build

%install
export GO111MODULE=off GOWORK=off GOTOOLCHAIN=local GOFLAGS= GOEXPERIMENT=
export GOPROXY=off GOSUMDB=off
mkdir -p "%{buildroot}%{go_sys_gopath}/%{go_import_path}"
cp -a "gopath/src/%{go_import_path}/." "%{buildroot}%{go_sys_gopath}/%{go_import_path}/"
%go_generate_provides -i %{go_import_path} -v %{version}

%check
export GO111MODULE=off GOWORK=off GOTOOLCHAIN=local GOFLAGS= GOEXPERIMENT=
export GOPROXY=off GOSUMDB=off
export GOPATH="$PWD/gopath:%{gopath}"
export GOCACHE="$PWD/.gocache"
packages=$(%{__go} list -e "%{go_import_path}/...")
packages=$(echo "$packages" | grep -v -x -E 'github\.com/moby/sys/user' || test $? -eq 1)
if [ -n "$packages" ]; then
  %{__go} test %{go_test_flags_default} $packages
fi

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
