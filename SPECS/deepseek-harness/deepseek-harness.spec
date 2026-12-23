# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           deepseek-harness
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        DeepSeek Harness command-line agent
%global npm_version %{lua:print((rpm.expand("%{version}"):gsub("~", "-")))}
License:        (BSD-2-Clause AND MIT) AND (MIT OR CC0-1.0) AND 0BSD AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND BlueOak-1.0.0 AND ISC AND LGPL-3.0-or-later AND MIT AND MPL-2.0 AND Python-2.0
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:ddae093cb441714092e8c32693771e16dbaafdf4a736d9c63be2389371b247d7
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh/-/dsh-%{npm_version}.tgz
#!RemoteAsset:  sha256:8868fee1dcffbba8bdd1449bb7ee90cfd155a4b7177fd0c77f5520ce9354e1a0
Source1:        https://github.com/chainsx/openRuyi/raw/dsh-vendor/dsh-node-modules-riscv64.tar.zst
#!RemoteAsset:  sha256:29a9b348e48b7ca218cbeea97b6c684d7aa2bb924cca6b4fa034fd2a8c9e9db7
Source2:        https://github.com/chainsx/openRuyi/raw/dsh-vendor/dsh-node-modules-x86_64.tar.zst
ExclusiveArch:  x86_64 riscv64

BuildRequires:  nodejs >= 26.13.1
BuildRequires:  tar
BuildRequires:  zstd
Requires:       nodejs >= 26.13.1

%description
DeepSeek Harness is a command-line agent for code understanding, editing,
and execution. It provides the dsh CLI and a bundled Node.js runtime
dependency tree.

%prep
%setup -q -n package
%ifarch riscv64
tar --use-compress-program=zstd -xf %{SOURCE1}
%endif
%ifarch x86_64
tar --use-compress-program=zstd -xf %{SOURCE2}
%endif

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a . %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh
install -d -m 0755 %{buildroot}%{_bindir}
ln -s ../lib/node_modules/@deepseek-ai/dsh/lib/bin.js %{buildroot}%{_bindir}/dsh

%check
%{buildroot}%{_bindir}/dsh --version

%files
%license LICENSE
%doc README.md
%{_prefix}/lib/node_modules/@deepseek-ai/dsh
%{_bindir}/dsh

%changelog
%autochangelog
