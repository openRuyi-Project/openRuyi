# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-img-sharp-libvips-linux-riscv64
Version:        1.3.4
Release:        %autorelease
Summary:        @img/sharp-libvips-linux-riscv64
License:        LGPL-3.0-or-later
URL:            https://www.npmjs.com/package/@img/sharp-libvips-linux-riscv64
VCS:            git:https://www.npmjs.com/package/@img/sharp-libvips-linux-riscv64.git
#!RemoteAsset:  sha256:79353a1a045bd02afca80063fcf199ac68decb7cf2bfbc503722fb524d6bded9
Source0:        https://registry.npmjs.org/@img/sharp-libvips-linux-riscv64/-/sharp-libvips-linux-riscv64-1.3.4.tgz
Provides:       npm(@img/sharp-libvips-linux-riscv64) = 1.3.4
ExclusiveArch:  riscv64

BuildRequires:  nodejs
Requires:       nodejs

%description
@img/sharp-libvips-linux-riscv64

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@img
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@img/sharp-libvips-linux-riscv64/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@img/sharp-libvips-linux-riscv64/package.json

%files
%{_prefix}/lib/node_modules/@img/sharp-libvips-linux-riscv64

%changelog
%autochangelog
