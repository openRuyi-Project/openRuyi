# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-img-sharp-linux-riscv64
Version:        0.35.5
Release:        %autorelease
Summary:        @img/sharp-linux-riscv64
License:        Apache-2.0
URL:            https://www.npmjs.com/package/@img/sharp-linux-riscv64
VCS:            git:https://www.npmjs.com/package/@img/sharp-linux-riscv64.git
#!RemoteAsset:  sha256:0498b72b4e555b80e2eab33693a3fa6e6fd08136ba02e75f6f5449540e7cdcc1
Source0:        https://registry.npmjs.org/@img/sharp-linux-riscv64/-/sharp-linux-riscv64-0.35.5.tgz
Provides:       npm(@img/sharp-linux-riscv64) = 0.35.5
ExclusiveArch:  riscv64

BuildRequires:  nodejs
Requires:       nodejs

%description
@img/sharp-linux-riscv64

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@img
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@img/sharp-linux-riscv64/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@img/sharp-linux-riscv64/package.json

%files
%{_prefix}/lib/node_modules/@img/sharp-linux-riscv64

%changelog
%autochangelog
