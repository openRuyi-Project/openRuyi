# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           moby-sys
%define go_import_path  github.com/moby/sys
%global go2spec_combine 1

%global go_submodules %{expand:
github.com/moby/sys/atomicwriter 0.1.0
github.com/moby/sys/capability 0.4.0
github.com/moby/sys/mount 0.3.5
github.com/moby/sys/mountinfo 0.7.2
github.com/moby/sys/reexec 0.1.0
github.com/moby/sys/sequential 0.7.0
github.com/moby/sys/signal 0.7.0
github.com/moby/sys/symlink 0.3.0
github.com/moby/sys/user 0.4.1
github.com/moby/sys/userns 0.1.0
}

# %check leaves out the tests of these packages.
%global go_test_exclude github.com/moby/sys/user

Name:           go-github-moby-sys
Version:        20260605
Release:        %autorelease
Summary:        Go system utility modules from Moby
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause
URL:            https://github.com/moby/sys
# Module: github.com/moby/sys/atomicwriter@v0.1.0
#!RemoteAsset:  sha256:a43a7148f3866be0752c515f32bd9ca1c96a4cc336b7e61af31932ee434da873
Source0:        https://proxy.golang.org/github.com/moby/sys/atomicwriter/@v/v0.1.0.zip#/module-0-v0.1.0.zip
# Module: github.com/moby/sys/capability@v0.4.0
#!RemoteAsset:  sha256:3502bba106a402fd440d1d4e8eb5ca741da4d70a674e8313725838ec8e22b44c
Source1:        https://proxy.golang.org/github.com/moby/sys/capability/@v/v0.4.0.zip#/module-1-v0.4.0.zip
# Module: github.com/moby/sys/mount@v0.3.5
#!RemoteAsset:  sha256:44fd91b502ef898dbd0bff014badde81e2496f95d32ab0c55f63a6f05192ef95
Source2:        https://proxy.golang.org/github.com/moby/sys/mount/@v/v0.3.5.zip#/module-2-v0.3.5.zip
# Module: github.com/moby/sys/mountinfo@v0.7.2
#!RemoteAsset:  sha256:94f79687bc3b72ca4cc60fafda851454fefc0ef04bdb4499e8c7c2b2e231b5d3
Source3:        https://proxy.golang.org/github.com/moby/sys/mountinfo/@v/v0.7.2.zip#/module-3-v0.7.2.zip
# Module: github.com/moby/sys/reexec@v0.1.0
#!RemoteAsset:  sha256:3d9e1e4628e61f0e86aab5a0f4f947396686e12102721590bd0966f3600bae22
Source4:        https://proxy.golang.org/github.com/moby/sys/reexec/@v/v0.1.0.zip#/module-4-v0.1.0.zip
# Module: github.com/moby/sys/sequential@v0.7.0
#!RemoteAsset:  sha256:7079b80c6b1ce943a924f1b6daa9fc05ba8ce1c6e37da354dca5aada6510291b
Source5:        https://proxy.golang.org/github.com/moby/sys/sequential/@v/v0.7.0.zip#/module-5-v0.7.0.zip
# Module: github.com/moby/sys/signal@v0.7.0
#!RemoteAsset:  sha256:a4cf779b1b9bc3e1232c9c66a98d518a33d65f7b2cdf2c327476963993b915ae
Source6:        https://proxy.golang.org/github.com/moby/sys/signal/@v/v0.7.0.zip#/module-6-v0.7.0.zip
# Module: github.com/moby/sys/symlink@v0.3.0
#!RemoteAsset:  sha256:c0036c97c9b7b7a246468165a968fedd974691161b083f1e7e99bafc58e57451
Source7:        https://proxy.golang.org/github.com/moby/sys/symlink/@v/v0.3.0.zip#/module-7-v0.3.0.zip
# Module: github.com/moby/sys/user@v0.4.1
#!RemoteAsset:  sha256:acfdb68bda18ee112adacf55e0b20752a1f5633c55fb020f2a10a9b2eeaec46a
Source8:        https://proxy.golang.org/github.com/moby/sys/user/@v/v0.4.1.zip#/module-8-v0.4.1.zip
# Module: github.com/moby/sys/userns@v0.1.0
#!RemoteAsset:  sha256:24c102bcc418dedc378fbcaa53b10251b35042f2e86bf088f773250064fe3080
Source9:        https://proxy.golang.org/github.com/moby/sys/userns/@v/v0.1.0.zip#/module-9-v0.1.0.zip

BuildArch:      noarch
BuildSystem:    golangmodules
# Upstream code does not pass the go vet checks that go test runs.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/sys/unix)

# These module roots hold no Go package, so the macro does not generate them.
Provides:       go(github.com/moby/sys) = %{version}

Requires:       go(golang.org/x/sys/unix)

%description
Go system utility modules from github.com/moby/sys.

%files
%license _go_licenses/*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
